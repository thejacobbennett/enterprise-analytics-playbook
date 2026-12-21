// Jacob Bennett - Enterprise Analytics Playbook
(Observation as text) as table =>
let
    Recorded = DateTimeZone.FixedUtcNow(),
    Output = #table(type table [Observation = text, ObservedUtc = datetimezone], {{Observation, Recorded}})
in
    Output
