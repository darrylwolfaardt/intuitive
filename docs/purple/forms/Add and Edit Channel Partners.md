# Form: Add and Edit Channel Partners

**Caption:** Add and Edit Channel Partner  
**Record Source:** Channel Partners  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Channel Partners.txt`

## Controls (13)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Channel Partner Label | Label | - |
| Label11 | Label | - |
| Channel Partner ID | TextBox | Channel Partner ID |
| Channel Partner | TextBox | Channel Partner |
| DeleteRec | CommandButton | - |
| Active | CheckBox | Active |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY(Forms![Frm Add and Edit Channel Partners]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
