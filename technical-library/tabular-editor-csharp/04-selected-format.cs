// Jacob Bennett - Enterprise Analytics Playbook
// Select homogeneous numeric measures OR confirmed date-only columns.
// Configure format strings deliberately; no guessing datetime from name.
bool apply = false;
string measureFormat = "#,0.00;(#,0.00);0.00";
string dateFormat = "yyyy-MM-dd";
var log = new System.Text.StringBuilder();
foreach (var m in Selected.Measures.ToList())
{
    if (m.FormatString == measureFormat) continue;
    log.AppendLine(m.DaxObjectFullName + ": " + m.FormatString + " -> " + measureFormat);
    if (apply) m.FormatString = measureFormat;
}
foreach (var c in Selected.Columns.ToList())
{
    if (c.DataType.ToString() != "DateTime") { log.AppendLine("Skipped non-date column: " + c.DaxObjectFullName); continue; }
    if (c.FormatString == dateFormat) continue;
    log.AppendLine(c.DaxObjectFullName + ": " + c.FormatString + " -> " + dateFormat);
    if (apply) c.FormatString = dateFormat;
}
Info((apply ? "Applied in memory. Review numeric/dynamic formats and date-time requirements.\n" : "Dry-run only.\n") + log.ToString());
