# Form: Add and Edit Minimum Age

**Caption:** Add and Edit Minimum Age  
**Record Source:** Minimum Age LookUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Minimum Age.txt`

## Controls (12)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Minimum Age Label | Label | - |
| Minimum Age ID | TextBox | Minimum Age ID |
| Minimum Age | TextBox | Minimum Age |
| DeleteRec | CommandButton | - |
| Grp | TextBox | Grp |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Minimum Age]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
