// Resolve a deployment-stage key against an approved catalog of nonsecret connection identifiers.
// Credential handling belongs to managed connections/gateway, never the catalog or source code.
(Environment as text, Catalog as table) as text =>
let
    Checked = FxRequireColumns(Catalog, {"Environment","ConnectionId"}),
    Choice = Text.Upper(Text.Trim(Environment),"en-US"),
    Matches = Table.SelectRows(Checked, each [Environment] <> null and Text.Upper(Text.Trim([Environment]),"en-US") = Choice),
    Id = if Table.RowCount(Matches) <> 1 then error "Environment must resolve to exactly one approved connection." else Matches{0}[ConnectionId],
    Result = if not Value.Is(Id,type text) or Text.Trim(Id) = "" then error "Invalid connection identifier." else Id
in
    Result
