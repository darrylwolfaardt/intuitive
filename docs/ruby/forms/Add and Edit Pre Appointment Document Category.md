# Form: Add and Edit Pre Appointment Document Category

**Caption:** Add and Edit Pre Appointment Document Category  
**Record Source:** Pre Appointment Document Categories  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit Pre Appointment Document Category.txt`

## Controls (13)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Pre Appointment Document Category Label | Label | - |
| Sort Order Label | Label | - |
| Pre Appointment Document Category ID | TextBox | Pre Appointment Document Category ID |
| Pre Appointment Document Category | TextBox | Pre Appointment Document Category |
| DeleteRec | CommandButton | - |
| Sort Order | TextBox | Sort Order |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Pre Appointment Document Category]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseForm_Click
- DeleteRec_Click
- NewRecord_Click
