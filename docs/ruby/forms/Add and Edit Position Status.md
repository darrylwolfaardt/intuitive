# Form: Add and Edit Position Status

**Caption:** Add and Edit Position Status  
**Record Source:** Position Status  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit Position Status.txt`

## Controls (14)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Application Status Label | Label | - |
| Label20 | Label | - |
| Label11 | Label | - |
| Position Status ID | TextBox | Position Status ID |
| Position Status | TextBox | Position Status |
| Sort Order | TextBox | Sort Order |
| Active | CheckBox | Active |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Position Status]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseForm_Click
- NewRecord_Click
