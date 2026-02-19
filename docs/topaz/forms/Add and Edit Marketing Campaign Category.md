# Form: Add and Edit Marketing Campaign Category

**Caption:** Add and Edit Marketing Campaign Category  
**Record Source:** Marketing Campaign Category LookUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\topaz\Forms\Frm Add and Edit Marketing Campaign Category.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Marketing Campaign Category Label | Label | - |
| Marketing Campaign Category ID | TextBox | Marketing Campaign Category ID |
| Marketing Campaign Category | TextBox | Marketing Campaign Category |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY(Forms![Frm Add and Edit Marketing Campaign Category]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
