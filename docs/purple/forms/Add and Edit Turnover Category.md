# Form: Add and Edit Turnover Category

**Caption:** Add and Edit Turnover Category  
**Record Source:** TurnoverCategoriesLookup  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Turnover Category.txt`

## Controls (17)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Turnover Category Label | Label | - |
| Label11 | Label | - |
| Label13 | Label | - |
| Label14 | Label | - |
| Turnover Category ID | TextBox | Turnover Category ID |
| Turnover Category | TextBox | Turnover Category |
| DeleteRec | CommandButton | - |
| Active | CheckBox | Active |
| Last Modified By | TextBox | Last Modified By |
| Date Modified | TextBox | Date Modified |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Turnover Category]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- Form_BeforeUpdate
- NewRecord_Click
