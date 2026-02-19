# Form: Add and Edit Entrepreneur Access

**Caption:** Add and Edit Entrepreneur Access  
**Record Source:** Entrepreneur Access LookUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Entrepreneur Access.txt`

## Controls (12)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Entrepreneur Access Label | Label | - |
| Entrepreneur Access ID | TextBox | Entrepreneur Access ID |
| Entrepreneur Access | TextBox | Entrepreneur Access |
| DeleteRec | CommandButton | - |
| Grp | TextBox | Grp |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Entrepreneur Access]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
