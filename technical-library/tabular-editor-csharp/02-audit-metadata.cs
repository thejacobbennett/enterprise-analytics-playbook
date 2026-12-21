// Jacob Bennett - Enterprise Analytics Playbook
// Read-only; flags candidates rather than asserting naming implies key semantics.
var log = new System.Text.StringBuilder();
foreach (var m in Model.AllMeasures.Where(x => !x.IsHidden && !x.Table.IsHidden))
{
    if (string.IsNullOrWhiteSpace(m.Description)) log.AppendLine("Missing description: " + m.DaxObjectFullName);
    if (string.IsNullOrWhiteSpace(m.FormatString)) log.AppendLine("Review format: " + m.DaxObjectFullName);
}
foreach (var c in Model.AllColumns.Where(x => !x.IsHidden && !x.Table.IsHidden))
{
    if (string.IsNullOrWhiteSpace(c.Description)) log.AppendLine("Missing column description: " + c.DaxObjectFullName);
    if (c.Name.EndsWith("Key", StringComparison.OrdinalIgnoreCase) || c.Name.EndsWith("Id", StringComparison.OrdinalIgnoreCase))
        log.AppendLine("Review technical-key candidate: " + c.DaxObjectFullName);
}
Info(log.Length == 0 ? "No candidates by these limited checks." : log.ToString());
