# Form: Add and Edit Admin Item

**Caption:** Add and Edit Admin Item  
**Record Source:** Admin Item LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit Admin Item.txt`

## Controls (13)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Admin Item Label | Label | - |
| Admin Item Duration Label | Label | - |
| Admin Item ID | TextBox | Admin Item ID |
| Admin Item | TextBox | Admin Item |
| DeleteRec | CommandButton | - |
| Admin Item Duration | TextBox | Admin Item Duration |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Admin Item]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseForm_Click
- DeleteRec_Click
- NewRecord_Click
