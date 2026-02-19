# Form: Add and Edit Training Courses

**Caption:** Add and Edit Training Course  
**Record Source:** Training Courses  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit Training Courses.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Course Label | Label | - |
| Training Course ID | TextBox | Training Course ID |
| Course | TextBox | Course |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Training Courses]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseForm_Click
- DeleteRec_Click
- NewRecord_Click
