// Disconnected named-date membership table; use explicit TREATAS + KEEPFILTERS in measures.
// The rolling ranges end at AsOfDate; a date may belong to multiple period labels.
(AsOfDate as date) as table =>
let
    OneDay = #duration(1,0,0,0),
    Ranges = {
        {"YTD", Date.StartOfYear(AsOfDate), 1},
        {"Trailing 3 months", Date.AddMonths(AsOfDate,-3) + OneDay, 2},
        {"Trailing 12 months", Date.AddMonths(AsOfDate,-12) + OneDay, 3},
        {"Trailing 24 months", Date.AddMonths(AsOfDate,-24) + OneDay, 4}
    },
    Rows = List.Combine(List.Transform(Ranges, (r) =>
        List.Transform(List.Dates(r{1}, Duration.Days(AsOfDate-r{1})+1, OneDay), each {r{0},_,r{2}}))),
    Result = #table(type table [Period=text, Date=date, Sort=Int64.Type], Rows)
in
    Result
