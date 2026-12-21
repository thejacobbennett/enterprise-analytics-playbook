// Import only approved entitlements; never infer grants, silently replace source errors, or expose the table to consumers.
// ScopeKey must already be a globally unique authorized entity key; normalize UPNs, reject blanks.
(AccessRows as table) as table =>
let
    Checked = FxRequireColumns(AccessRows, {"ScopeKey","UPN"}),
    Selected = Table.SelectColumns(Checked, {"ScopeKey","UPN"}),
    ValidText = (v as any) as logical => Value.Is(v,type text) and Text.Trim(v) <> "",
    Valid = List.AllTrue(List.Transform(Table.ToRecords(Selected), each ValidText([ScopeKey]) and ValidText([UPN]) and Text.Contains(Text.Trim([UPN]),"@"))),
    Typed = if not Valid then error "Access source contains missing or invalid scope keys or UPNs." else
        Table.TransformColumns(Selected, {{"ScopeKey",each Text.Trim(_),type text},{"UPN",each Text.Lower(Text.Trim(_),"en-US"),type text}}),
    Result = Table.Distinct(Typed,{"ScopeKey","UPN"})
in
    Result
