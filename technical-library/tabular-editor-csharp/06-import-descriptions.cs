// Jacob Bennett - Enterprise Analytics Playbook
// Strict TSV format: Type<TAB>Table<TAB>Object<TAB>Description. No embedded tabs/newlines.
// Review definitions with business owners. Validate every row and reject duplicates before editing.
bool apply = false;
bool overwriteExisting = false;
string path = @"C:\Temp\reviewed-descriptions.tsv"; // Change to approved local file.
if (!System.IO.File.Exists(path)) { Info("Configure a valid local TSV path."); return; }
var lines = System.IO.File.ReadAllLines(path);
if (lines.Length == 0 || lines[0].TrimStart('\uFEFF') != "Type\tTable\tObject\tDescription") { Info("Unexpected header; no changes."); return; }
var pending = new List<Action>();
var seen = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
var log = new System.Text.StringBuilder();
int errors = 0;
for (int i = 1; i < lines.Length; i++)
{
    if (string.IsNullOrWhiteSpace(lines[i])) continue;
    var p = lines[i].Split('\t');
    if (p.Length != 4 || p.Any(string.IsNullOrWhiteSpace) || !seen.Add(p[0] + "\t" + p[1] + "\t" + p[2])) { errors++; log.AppendLine("Invalid/duplicate row " + (i + 1)); continue; }
    var t = Model.Tables.FirstOrDefault(x => x.Name == p[1]);
    if (t == null) { errors++; log.AppendLine("Table not found at row " + (i + 1)); continue; }
    string desc = p[3];
    if (p[0] == "Measure")
    {
        var m = t.Measures.FirstOrDefault(x => x.Name == p[2]);
        if (m == null) { errors++; log.AppendLine("Measure missing at row " + (i + 1)); continue; }
        if (m.Description == desc || (!overwriteExisting && !string.IsNullOrWhiteSpace(m.Description))) continue;
        pending.Add(() => m.Description = desc); log.AppendLine("Measure: " + m.DaxObjectFullName);
    }
    else if (p[0] == "Column")
    {
        var c = t.Columns.FirstOrDefault(x => x.Name == p[2]);
        if (c == null) { errors++; log.AppendLine("Column missing at row " + (i + 1)); continue; }
        if (c.Description == desc || (!overwriteExisting && !string.IsNullOrWhiteSpace(c.Description))) continue;
        pending.Add(() => c.Description = desc); log.AppendLine("Column: " + c.DaxObjectFullName);
    }
    else { errors++; log.AppendLine("Unsupported type at row " + (i + 1)); }
}
if (errors > 0) { Info("Batch rejected; no changes.\n" + log); return; }
if (apply) foreach (var action in pending) action();
Info((apply ? "Applied in memory.\n" : "Dry-run only.\n") + log.ToString());
