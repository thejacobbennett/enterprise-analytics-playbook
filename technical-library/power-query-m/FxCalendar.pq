// Jacob Bennett - Enterprise Analytics Playbook
(StartDate as date, EndDate as date) as table =>
let
    Days = if EndDate < StartDate then error "End date precedes start date" else Duration.Days(EndDate - StartDate) + 1,
    Dates = Table.FromList(List.Dates(StartDate, Days, #duration(1, 0, 0, 0)), Splitter.SplitByNothing(), {"Date"}),
    Typed = Table.TransformColumnTypes(Dates, {{"Date", type date}}),
    Y = Table.AddColumn(Typed, "Year", each Date.Year([Date]), Int64.Type),
    M = Table.AddColumn(Y, "MonthNumber", each Date.Month([Date]), Int64.Type),
    N = Table.AddColumn(M, "MonthName", each Date.ToText([Date], "MMMM", "en-US"), type text),
    E = Table.AddColumn(N, "MonthEnd", each Date.EndOfMonth([Date]), type date),
    I = Table.AddColumn(E, "MonthIndex", each [Year] * 12 + [MonthNumber] - 1, Int64.Type),
    Label = Table.AddColumn(I, "YearMonth", each Date.ToText([Date], "yyyy-MM", "en-US"), type text)
in
    Label
