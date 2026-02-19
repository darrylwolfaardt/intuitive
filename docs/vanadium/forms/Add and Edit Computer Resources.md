# Form: Add and Edit Computer Resources

**Caption:** Add and Edit Computer Resource  
**Record Source:** Computer Resource LookUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Computer Resources.txt`

## Controls (12)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Computer Resource Label | Label | - |
| Computer Resource ID | TextBox | Computer Resource ID |
| Computer Resource | TextBox | Computer Resource |
| DeleteRec | CommandButton | - |
| Grp | TextBox | Grp |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Computer Resources]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
