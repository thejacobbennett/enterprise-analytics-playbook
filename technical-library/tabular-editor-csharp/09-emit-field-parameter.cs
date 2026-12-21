// Jacob Bennett - Enterprise Analytics Playbook
// Read-only. Select approved visible fields. Generate supported three-element tuples for an EXISTING native field parameter.
// Never add supplemental columns to this expression; keep metadata in a separate catalog.
var rows = new List<string>();
var names = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
int ordinal = 0;
foreach (var c in Selected.Columns.Where(x => !x.IsHidden && !x.Table.IsHidden))
{
    var label = c.Table.Name + " - " + c.Name;
    if (!names.Add(label)) continue;
    rows.Add("(\"" + label.Replace("\"", "\"\"") + "\", NAMEOF ( " + c.DaxObjectFullName + " ), " + ordinal++ + ")");
}
foreach (var m in Selected.Measures.Where(x => !x.IsHidden && !x.Table.IsHidden))
{
    var label = m.Table.Name + " - " + m.Name;
    if (!names.Add(label)) continue;
    rows.Add("(\"" + label.Replace("\"", "\"\"") + "\", NAMEOF ( " + m.DaxObjectFullName + " ), " + ordinal++ + ")");
}
Info(rows.Count == 0 ? "Select approved fields first." : "{\n" + string.Join(",\n", rows) + "\n}");
