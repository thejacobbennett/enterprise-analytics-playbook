// Return whole calendar years covering a role's observed source dates.
// Explicitly fail for empty ranges or incomplete shared calendar; sort by date.
(Calendar as table, RoleDates as list) as table =>
let
    Checked = FxRequireColumns(Calendar, {"Date"}),
    ValidDates = List.Transform(List.RemoveNulls(RoleDates), each Date.From(_)),
    Bounds = if List.IsEmpty(ValidDates) then error "Role date range is empty; define explicit fallback years." else
        [First = Date.StartOfYear(List.Min(ValidDates)), Last = Date.EndOfYear(List.Max(ValidDates))],
    Selected = Table.SelectRows(Checked, each [Date] >= Bounds[First] and [Date] <= Bounds[Last]),
    Expected = Duration.Days(Bounds[Last] - Bounds[First]) + 1,
    Keys = Selected[Date],
    Valid = Table.RowCount(Selected) = Expected and List.Count(List.Distinct(Keys)) = Expected,
    Output = if Valid then Table.Sort(Selected, {{"Date", Order.Ascending}}) else error "Shared calendar has missing or duplicate role dates."
in
    Output
