// Jacob Bennett · Bulldog Analytics
// Convert a known instant; US post-2007 DST rules for observing zones only.
// Always retain the original UTC instant for audit. No inference of a user's zone.
(UtcInstant as datetimezone, StandardOffsetHours as number, ObservesDst as logical) as datetimezone =>
let
    OffsetValid = Number.RoundDown(StandardOffsetHours) = StandardOffsetHours and StandardOffsetHours >= -10 and StandardOffsetHours <= -4,
    Utc = if OffsetValid then DateTimeZone.ToUtc(UtcInstant) else error "Use an approved whole-hour US standard offset.",
    LocalStandard = DateTimeZone.SwitchZone(Utc, StandardOffsetHours),
    Year = Date.Year(DateTimeZone.RemoveZone(LocalStandard)),
    FirstSunday = (anchor as date) as number => Date.Day(anchor) + Number.Mod(7 - Date.DayOfWeek(anchor, Day.Sunday), 7),
    StartDay = FirstSunday(#date(Year, 3, 8)),
    EndDay = FirstSunday(#date(Year, 11, 1)),
    StartInstant = DateTimeZone.ToUtc(#datetimezone(Year, 3, StartDay, 2, 0, 0, StandardOffsetHours, 0)),
    EndInstant = DateTimeZone.ToUtc(#datetimezone(Year, 11, EndDay, 2, 0, 0, StandardOffsetHours + 1, 0)),
    Offset = if not ObservesDst then StandardOffsetHours
             else if Year < 2007 then error "Historical or non-US zone rules require a governed timezone service."
             else if Utc >= StartInstant and Utc < EndInstant then StandardOffsetHours + 1 else StandardOffsetHours
in
    DateTimeZone.SwitchZone(Utc, Offset, 0)
