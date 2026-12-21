// Jacob Bennett - Enterprise Analytics Playbook
// A sort relationship is valid only if every displayed label maps to exactly one sort value.
// Review actual data and avoid cycles before apply. Explicit named table and column pairs.
bool apply = false;
string calendarTable = "Date";
var pairs = new Dictionary<string, string> { {"MonthName", "MonthNumber"}, {"YearMonth", "MonthIndex"} };
var t = Model.Tables.FirstOrDefault(x => x.Name == calendarTable);
var log = new System.Text.StringBuilder();
if (t == null) { Info("Configured calendar not found; no changes."); return; }
foreach (var pair in pairs)
{
    var label = t.Columns.FirstOrDefault(x => x.Name == pair.Key);
    var order = t.Columns.FirstOrDefault(x => x.Name == pair.Value);
    if (label == null || order == null || label == order) { log.AppendLine("Skipped missing or invalid pair: " + pair.Key); continue; }
    if (label.SortByColumn == order) continue;
    if (label.SortByColumn != null) { log.AppendLine("Skipped existing distinct mapping: " + label.DaxObjectFullName); continue; }
    log.AppendLine(label.DaxObjectFullName + " -> " + order.DaxObjectFullName);
    if (apply) label.SortByColumn = order;
}
Info((apply ? "Applied in memory. Validate mapping cardinality and report sort.\n" : "Dry-run only.\n") + log.ToString());
