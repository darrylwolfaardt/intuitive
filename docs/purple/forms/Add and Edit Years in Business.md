# Form: Add and Edit Years in Business

**Caption:** Add and Edit Years in Business  
**Record Source:** YearsinBusinessLookup  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Years in Business.txt`

## Controls (17)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Years in Business Label | Label | - |
| Label11 | Label | - |
| Label13 | Label | - |
| Label14 | Label | - |
| Years in Business ID | TextBox | Years in Business ID |
| Years in Business | TextBox | Years in Business |
| DeleteRec | CommandButton | - |
| Active | CheckBox | Active |
| Last Modified By | TextBox | Last Modified By |
| Date Modified | TextBox | Date Modified |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Years in Business]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- Form_BeforeUpdate
- NewRecord_Click
