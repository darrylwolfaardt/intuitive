# Form: Add and Edit Race

**Caption:** Add and Edit Race  
**Record Source:** RaceLookup  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Race.txt`

## Controls (17)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Race Label | Label | - |
| Label11 | Label | - |
| Label13 | Label | - |
| Label14 | Label | - |
| Race ID | TextBox | Race ID |
| Race | TextBox | Race |
| DeleteRec | CommandButton | - |
| Active | CheckBox | Active |
| Last Modified By | TextBox | Last Modified By |
| Date Modified | TextBox | Date Modified |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Race]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- Form_BeforeUpdate
- NewRecord_Click
