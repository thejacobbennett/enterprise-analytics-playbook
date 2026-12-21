// Paste as a new query after installing FxCalendar, FxRequireColumns, and the referenced function files.
// Returns one row per test. This does not validate source folding or service-side security.
let
    Calendar = FxCalendarAttributes(#date(2024,1,1), #date(2025,12,31), #date(2025,1,15)),
    Jan = Calendar{[Date=#date(2025,1,1)]},
    Prior = Calendar{[Date=#date(2024,12,1)]},
    ISO = Calendar{[Date=#date(2024,12,30)]},
    Role = FxRoleDateRange(Calendar, {#date(2024,3,1),#date(2024,4,1)}),
    BeforeDst = FxUsLocalTime(#datetimezone(2025,3,9,7,59,59,0,0),-6,true),
    AtDst = FxUsLocalTime(#datetimezone(2025,3,9,8,0,0,0,0),-6,true),
    BeforeFall = FxUsLocalTime(#datetimezone(2025,11,2,6,59,59,0,0),-6,true),
    AtFall = FxUsLocalTime(#datetimezone(2025,11,2,7,0,0,0,0),-6,true),
    Aligned = FxAlignOptionalColumns(#table({"Key","Renamed_101"},{{1,"x"}}),{"Key"},{"Label_101","Missing_102"}),
    MissingRequired = try Table.ColumnNames(FxAlignOptionalColumns(#table({"Other"},{{1}}),{"Key"},{} )[Table]),
    Ambiguous = try Table.ColumnNames(FxAlignOptionalColumns(#table({"Key","A_101","B_101"},{{1,2,3}}),{"Key"},{"Label_101"})[Table]),
    Access = FxNormalizeAccessMap(#table({"ScopeKey","UPN"},{{"A"," USER@EXAMPLE.INVALID "},{"A","user@example.invalid"}})),
    BadAccess = try Table.RowCount(Table.Buffer(FxNormalizeAccessMap(#table({"ScopeKey","UPN"},{{"", "user@example.invalid"}})))),
    Resolved = FxResolveFeedName({"Renamed_101","Other_202"},"Old_101",{}),
    AmbiguousFeed = FxResolveFeedName({"A_101","B_101"},"Old_101",{}),
    Stage = FxEnvironmentConnection("DEV",#table({"Environment","ConnectionId"},{{"DEV","synthetic-dev"}})),
    Membership = FxRelativePeriods(#date(2025,1,15)),
    Obs = FxRefreshDiagnostics(#table(type table [Source=text,ObservedUtc=nullable datetimezone],{{"SyntheticFact",null}}),#datetimezone(2025,1,15,12,0,0,0,0)),
    Results = {
        {"Calendar leap-year and full-year rows",Table.RowCount(Calendar)=731},
        {"Current and prior month",Jan[RelativeMonth]="Current" and Prior[RelativeMonth]="Prior" and Prior[MonthOffset]=-1},
        {"ISO year rollover",ISO[ISOYear]=2025 and ISO[ISOWeek]=1},
        {"Role extends to full leap year",Table.RowCount(Role)=366},
        {"DST spring instant",DateTimeZone.ZoneHours(BeforeDst)=-6 and DateTimeZone.ZoneHours(AtDst)=-5},
        {"DST autumn instant",DateTimeZone.ZoneHours(BeforeFall)=-5 and DateTimeZone.ZoneHours(AtFall)=-6},
        {"Schema stable-ID alias",Aligned[Table]{0}[Label_101]="x" and Aligned[Table]{0}[Missing_102]=null},
        {"Missing required fails",MissingRequired[HasError]},
        {"Ambiguous aliases fail",Ambiguous[HasError]},
        {"Grant normalization and deduplication",Table.RowCount(Access)=1 and Access{0}[UPN]="user@example.invalid"},
        {"Invalid grant fails",BadAccess[HasError]},
        {"Navigation alias",Resolved[FoundName]="Renamed_101" and Resolved[Status]="Adapted"},
        {"Ambiguous navigation stays unresolved",AmbiguousFeed[FoundName]=null and AmbiguousFeed[Status]="Ambiguous"},
        {"Environment allowlist",Stage="synthetic-dev"},
        {"Overlapping period membership",Table.RowCount(Table.SelectRows(Membership, each [Date]=#date(2025,1,15)))=4},
        {"Unknown source timestamp preserved",Obs{[Source="SyntheticFact"]}[ObservedUtc]=null}
    }
in
    #table(type table [Test=text,Pass=logical],Results)
