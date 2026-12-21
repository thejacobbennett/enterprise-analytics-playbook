// Resolve an optional navigation entry by exact name, or a unique immutable numeric suffix.
// Never select a reserved entry already assigned to another model table. Caller explicitly decides whether missing is permissible.
(Names as list, ExpectedName as text, ReservedNames as list) as record =>
let
    Valid = List.Count(List.Distinct(Names)) = List.Count(Names),
    Checked = if Valid then Names else error "Feed navigation contains duplicate names.",
    IdOf = (n as text) as nullable text =>
        if not Text.Contains(n,"_") then null else
        let id = List.Last(Text.Split(n,"_")) in
        if id <> "" and Text.Select(id,{"0".."9"}) = id then id else null,
    Identifier = IdOf(ExpectedName),
    Candidates = if Identifier = null then {} else List.Select(List.Difference(Checked, ReservedNames), each IdOf(_) = Identifier),
    Exact = List.Contains(Checked, ExpectedName) and not List.Contains(ReservedNames, ExpectedName),
    Result = if Exact then [FoundName=ExpectedName, Status="Exact", Candidates={ExpectedName}]
             else if List.Count(Candidates)=1 then [FoundName=Candidates{0}, Status="Adapted", Candidates=Candidates]
             else if List.Count(Candidates)>1 then [FoundName=null, Status="Ambiguous", Candidates=Candidates]
             else [FoundName=null, Status="Missing", Candidates={}]
in
    Result
