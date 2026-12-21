// Jacob Bennett - Enterprise Analytics Playbook
// Requires INFO.VIEW support and suitable model permissions. Review the whole design first.
// A calculated metadata table can expose information to consumers; hiding is NOT security.
// Opt-in only after approving documentation audience. Never remove or replace an existing table.
bool apply = false;
bool audienceApproved = false;
string tableName = "_PortfolioMeasureCatalog";
string expression = @"SELECTCOLUMNS ( FILTER ( INFO.VIEW.MEASURES(), NOT [IsHidden] ), ""Measure"", [Name], ""Home Table"", [Table], ""Description"", [Description] )";
if (Model.Tables.Any(x => string.Equals(x.Name, tableName, StringComparison.OrdinalIgnoreCase))) { Info("Existing table; no changes. Review migration manually."); return; }
if (!apply || !audienceApproved) { Info("Dry-run / approval required. Proposed new table: " + tableName + "\n" + expression); return; }
var t = Model.AddCalculatedTable(tableName, expression);
t.IsHidden = true;
Info("Created in memory. Validate refresh, metadata exposure and authorization before saving/deploying.");
