// Extend the existing FxCalendar; preserve its column names and contract.
// AsOfDate is explicit and reproducible. This function does not infer fiscal definitions.
(StartDate as date, EndDate as date, AsOfDate as date) as table =>
let
    Base = FxCalendar(StartDate, EndDate),
    Add = Table.AddColumn(Base, "CalendarAttributes", each
        let
            d = [Date],
            isoThursday = Date.AddDays(d, 3 - Date.DayOfWeek(d, Day.Monday)),
            monthOffset = (Date.Year(d) - Date.Year(AsOfDate)) * 12 + Date.Month(d) - Date.Month(AsOfDate),
            quarterOffset = (Date.Year(d) - Date.Year(AsOfDate)) * 4 + Date.QuarterOfYear(d) - Date.QuarterOfYear(AsOfDate)
        in [
            DateKey = Date.Year(d) * 10000 + Date.Month(d) * 100 + Date.Day(d),
            QuarterNumber = Date.QuarterOfYear(d),
            YearQuarter = Text.From(Date.Year(d), "en-US") & "-Q" & Text.From(Date.QuarterOfYear(d), "en-US"),
            StartOfMonth = Date.StartOfMonth(d),
            MonthShort = Date.ToText(d, "MMM", "en-US"),
            StartOfWeek = Date.StartOfWeek(d, Day.Monday),
            ISOWeek = Number.IntegerDivide(Date.DayOfYear(isoThursday) - 1, 7) + 1,
            ISOYear = Date.Year(isoThursday),
            DayOfWeek = Date.DayOfWeek(d, Day.Monday) + 1,
            IsWeekday = Date.DayOfWeek(d, Day.Monday) < 5,
            DayOffset = Duration.Days(d - AsOfDate),
            WeekOffset = Number.IntegerDivide(Duration.Days(Date.StartOfWeek(d, Day.Monday) - Date.StartOfWeek(AsOfDate, Day.Monday)), 7),
            MonthOffset = monthOffset,
            QuarterOffset = quarterOffset,
            YearOffset = Date.Year(d) - Date.Year(AsOfDate),
            RelativeYear = if Date.Year(d) = Date.Year(AsOfDate) then "Current" else if Date.Year(d) = Date.Year(AsOfDate)-1 then "Prior" else Text.From(Date.Year(d), "en-US"),
            RelativeMonth = if monthOffset = 0 then "Current" else if monthOffset = -1 then "Prior" else Date.ToText(d,"yyyy-MM","en-US"),
            IsFuture = d > AsOfDate
        ]),
    Names = {"DateKey","QuarterNumber","YearQuarter","StartOfMonth","MonthShort","StartOfWeek","ISOWeek","ISOYear","DayOfWeek","IsWeekday","DayOffset","WeekOffset","MonthOffset","QuarterOffset","YearOffset","RelativeYear","RelativeMonth","IsFuture"},
    Expanded = Table.ExpandRecordColumn(Add, "CalendarAttributes", Names),
    Types = {{"DateKey",Int64.Type},{"QuarterNumber",Int64.Type},{"YearQuarter",type text},{"StartOfMonth",type date},{"MonthShort",type text},{"StartOfWeek",type date},{"ISOWeek",Int64.Type},{"ISOYear",Int64.Type},{"DayOfWeek",Int64.Type},{"IsWeekday",type logical},{"DayOffset",Int64.Type},{"WeekOffset",Int64.Type},{"MonthOffset",Int64.Type},{"QuarterOffset",Int64.Type},{"YearOffset",Int64.Type},{"RelativeYear",type text},{"RelativeMonth",type text},{"IsFuture",type logical}},
    Result = Table.TransformColumnTypes(Expanded, Types)
in
    Result
