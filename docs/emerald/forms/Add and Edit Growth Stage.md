# Form: Add and Edit Growth Stage

**Caption:** Add and Edit Growth Stage  
**Record Source:** Growth Stage LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Growth Stage.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Growth Stage Label | Label | - |
| Growth Stage ID | TextBox | Growth Stage ID |
| Growth Stage | TextBox | Growth Stage |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Growth Stage]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
