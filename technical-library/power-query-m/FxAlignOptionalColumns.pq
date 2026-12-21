// Required fields are exact and fail closed. Only optional fields listed in the governed schema may match a numeric suffix ID.
// Ambiguous aliases fail, missing optional fields become null, unexpected fields are reported.
(Source as table, Required as list, Optional as list) as record =>
let
    Expected = List.Combine({Required, Optional}),
    ContractValid = List.Count(List.Distinct(Expected)) = List.Count(Expected) and List.AllTrue(List.Transform(Expected, each Value.Is(_, type text))),
    Found = if ContractValid then Table.ColumnNames(Source) else error "Schema contract contains duplicate or non-text column names.",
    MissingRequired = List.Difference(Required, Found),
    RequiredChecked = if List.IsEmpty(MissingRequired) then Source else error Error.Record("SchemaContract","Required fields are missing",[Missing=MissingRequired]),
    IdOf = (name as text) as nullable text =>
        if not Text.Contains(name,"_") then null else
        let s = List.Last(Text.Split(name,"_"))
        in if s <> "" and Text.Select(s,{"0".."9"}) = s then s else null,
    MissingOptional = List.Difference(Optional, Found),
    Unclaimed = List.Difference(Found, Expected),
    Matches = List.Transform(MissingOptional, (old) =>
        let
            id = IdOf(old),
            candidates = if id = null then {} else List.Select(Unclaimed, each IdOf(_) = id),
            targets = if id = null then {} else List.Select(MissingOptional, each IdOf(_) = id)
        in
            if List.Count(candidates) > 1 or (not List.IsEmpty(candidates) and List.Count(targets) > 1)
            then error Error.Record("SchemaContract","Ambiguous optional-field identifier",[Target=old,Candidates=candidates])
            else if List.Count(candidates) = 1 then {candidates{0},old} else null),
    Renamed = List.RemoveNulls(Matches),
    MissingAfter = List.Difference(MissingOptional, List.Transform(Renamed, each _{1})),
    Unexpected = List.Difference(Unclaimed, List.Transform(Renamed, each _{0})),
    Aligned = Table.SelectColumns(Table.RenameColumns(RequiredChecked, Renamed), Expected, MissingField.UseNull),
    // Force validation of names and mappings even when a consumer reads only diagnostic fields.
    Result = if List.IsEmpty(MissingRequired) and List.Count(Table.ColumnNames(Aligned)) = List.Count(Expected)
             then [Table=Aligned, Renamed=Renamed, MissingOptional=MissingAfter, Unexpected=Unexpected]
             else error "Schema alignment failed."
in
    Result
