// Jacob Bennett - Enterprise Analytics Playbook
// Select only confirmed technical key columns after verifying downstream dependencies.
// Dry-run by default. No save, deletion or automatic naming heuristic.
bool apply = false;
var log = new System.Text.StringBuilder();
foreach (var c in Selected.Columns.ToList())
{
    if (c.IsHidden && c.SummarizeBy.ToString() == "None") continue;
    log.AppendLine(c.DaxObjectFullName + ": hide and set SummarizeBy None");
    if (apply) { c.IsHidden = true; c.SummarizeBy = AggregateFunction.None; }
}
Info((apply ? "Applied in memory. Review before saving.\n" : "Dry-run only. Select confirmed keys.\n") + log.ToString());
