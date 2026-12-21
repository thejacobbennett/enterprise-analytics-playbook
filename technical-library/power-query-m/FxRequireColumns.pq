// Jacob Bennett - Enterprise Analytics Playbook
(Input as table, Required as list) as table =>
let
    Missing = List.Difference(Required, Table.ColumnNames(Input)),
    Checked = if List.IsEmpty(Missing) then Input else error Error.Record("SchemaContract", "Required columns are missing", [Missing = Missing])
in
    Checked
