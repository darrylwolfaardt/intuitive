# Form: Add and Edit Submission Status

**Caption:** Add and Edit Submission Status  
**Record Source:** Submission Status  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\amber\Forms\Frm Add and Edit Submission Status.txt`

## Controls (16)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Status Label | Label | - |
| Label11 | Label | - |
| Label20 | Label | - |
| Label27 | Label | - |
| Submission Status ID | TextBox | Submission Status ID |
| Submission Status | TextBox | Submission Status |
| Active | CheckBox | Active |
| Sort Order | TextBox | Sort Order |
| Own Bookkeeper Only | CheckBox | Own Bookkeeper Only |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Submission Status]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseForm_Click
- NewRecord_Click
