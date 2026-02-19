# Form: Add and Edit Marketing Element

**Caption:** Add and Edit Marketing Element  
**Record Source:** Marketing Element LookUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Marketing Element.txt`

## Controls (12)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Marketing Element Label | Label | - |
| Marketing Element ID | TextBox | Marketing Element ID |
| Marketing Element | TextBox | Marketing Element |
| DeleteRec | CommandButton | - |
| Grp | TextBox | Grp |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Marketing Element]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
