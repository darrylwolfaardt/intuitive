# Form: Add and Edit Investigation Process Result

**Caption:** Add and Edit Investigation Process Result  
**Record Source:** Investigation Process Result LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit Investigation Process Result.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Investigation Process Result Label | Label | - |
| Investigation Process Result ID | TextBox | Investigation Process Result ID |
| Investigation Process Result | TextBox | Investigation Process Result |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Investigation Process Result]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseForm_Click
- DeleteRec_Click
- NewRecord_Click
