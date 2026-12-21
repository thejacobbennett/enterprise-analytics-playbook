// Jacob Bennett - Enterprise Analytics Playbook
// Read-only; report local metadata, not DAX expressions or connection strings.
var log = new System.Text.StringBuilder();
log.AppendLine("Table | Columns | Measures | Hidden | Missing table description");
foreach (var t in Model.Tables.OrderBy(x => x.Name))
    log.AppendLine(t.Name + " | " + t.Columns.Count + " | " + t.Measures.Count + " | " + t.IsHidden + " | " + string.IsNullOrWhiteSpace(t.Description));
log.AppendLine("Visible measures missing description: " + Model.AllMeasures.Count(m => !m.IsHidden && !m.Table.IsHidden && string.IsNullOrWhiteSpace(m.Description)));
Info(log.ToString());
