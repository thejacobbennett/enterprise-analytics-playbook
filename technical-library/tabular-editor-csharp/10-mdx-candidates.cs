// Jacob Bennett - Enterprise Analytics Playbook
// Read-only candidate inventory. Hidden does not mean safe to disable MDX availability.
// Review hierarchy, sort-by, variation, calendar, Excel/report and calculation dependencies.
var log = new System.Text.StringBuilder();
foreach (var c in Model.AllColumns.Where(x => x.IsHidden && x.IsAvailableInMDX))
    log.AppendLine("Candidate for manual review: " + c.DaxObjectFullName);
Info(log.Length == 0 ? "No candidates by this limited test." : log.ToString());
