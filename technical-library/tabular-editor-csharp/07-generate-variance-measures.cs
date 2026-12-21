// Jacob Bennett - Enterprise Analytics Playbook
// Configure exact existing measures and a destination table. No overwrite on collisions.
// Generates only comparisons, not the source measures. Use reviewed variance convention.
bool apply = false;
string actualName = "Actual Revenue", budgetName = "Budget Revenue", targetName = "Ledger", prefix = "Revenue";
var actual = Model.AllMeasures.FirstOrDefault(x => x.Name == actualName);
var budget = Model.AllMeasures.FirstOrDefault(x => x.Name == budgetName);
var target = Model.Tables.FirstOrDefault(x => x.Name == targetName);
if (actual == null || budget == null || target == null) { Info("Missing configured dependencies; no changes."); return; }
var a = actual.DaxObjectFullName; var b = budget.DaxObjectFullName;
var delta = "IF ( ISBLANK ( " + a + " ) || ISBLANK ( " + b + " ), BLANK (), " + a + " - " + b + " )";
var entries = new[] { new { Name = prefix + " Variance", Expr = delta, Format = "#,0.00;(#,0.00);0.00" }, new { Name = prefix + " Variance Pct", Expr = "DIVIDE ( " + delta + ", ABS ( " + b + " ) )", Format = "0.0%;(0.0%);0.0%" } };
var log = new System.Text.StringBuilder();
foreach (var item in entries)
{
    if (Model.AllMeasures.Any(x => string.Equals(x.Name, item.Name, StringComparison.OrdinalIgnoreCase))) { log.AppendLine("Skipped existing measure: " + item.Name); continue; }
    log.AppendLine(item.Name + " = " + item.Expr);
    if (apply)
    {
        var m = target.AddMeasure(item.Name, item.Expr, "Comparisons");
        m.FormatString = item.Format;
        m.Description = "Actual minus comparison; percentage uses absolute comparison denominator. Missing data remains blank.";
    }
}
Info((apply ? "Created in memory. Validate before saving.\n" : "Dry-run only.\n") + log.ToString());
