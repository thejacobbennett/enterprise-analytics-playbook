// Observations, not refresh completion. Source timestamps must be genuine timezone-aware load stamps.
// Required schema: Source (unique text), ObservedUtc (nullable datetimezone). No source credentials or private metadata.
(SourceStamps as table, ModelObservedUtc as datetimezone) as table =>
let
    Checked = FxRequireColumns(SourceStamps, {"Source","ObservedUtc"}),
    Base = Table.SelectColumns(Checked, {"Source","ObservedUtc"}),
    Names = Base[Source],
    Valid = List.AllTrue(List.Transform(Names, each Value.Is(_,type text) and Text.Trim(_) <> "" and _ <> "SemanticModel"))
        and List.Count(Names) = List.Count(List.Distinct(Names)),
    Normalize = if not Valid then error "Observation names must be unique and nonblank; SemanticModel is reserved."
        else Table.TransformColumns(Base, {{"ObservedUtc", each if _ = null then null else if Value.Is(_,type datetimezone) then DateTimeZone.ToUtc(_) else error "Source stamp requires explicit timezone", type nullable datetimezone}}),
    ModelRow = #table(type table [Source=text, ObservedUtc=nullable datetimezone], {{"SemanticModel", DateTimeZone.ToUtc(ModelObservedUtc)}}),
    Combined = Table.Combine({ModelRow, Normalize}),
    Result = Table.AddColumn(Combined, "ObservationType", each if [Source] = "SemanticModel" then "Query evaluation" else "Source load observation", type text)
in
    Result
