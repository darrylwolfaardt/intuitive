# Form: Add and Edit Audit Check List

**Caption:** Add and Edit Audit Check List  
**Record Source:** VA Pack Audit Score Template  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\audit\Forms\Frm Add and Edit Audit Check List.txt`

## Controls (15)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| VA Pack Audit Score Item Label | Label | - |
| VA Pack Audit Score Sort Order Label | Label | - |
| VA Pack Audit Possible Score Label | Label | - |
| VA Pack Audit Standard Item Label | Label | - |
| VA Pack Audit Score Template ID | TextBox | VA Pack Audit Score Template ID |
| VA Pack Audit Score Item | TextBox | VA Pack Audit Score Item |
| VA Pack Audit Score Sort Order | TextBox | VA Pack Audit Score Sort Order |
| VA Pack Audit Possible Score | TextBox | VA Pack Audit Possible Score |
| VA Pack Audit Standard Item | CheckBox | VA Pack Audit Standard Item |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY(Forms![Frm Add and Edit Audit Check List]) |
| Label24 | Label | - |

## Event Procedures

- CloseForm_Click
- NewRecord_Click
