# Form: Add and Edit Hearing Process Outcome

**Caption:** Add and Edit Hearing Process Outcome  
**Record Source:** Hearing Process Outcome LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit Hearing Process Outcome.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Hearing Process Outcome Label | Label | - |
| Hearing Process Outcome ID | TextBox | Hearing Process Outcome ID |
| Hearing Process Outcome | TextBox | Hearing Process Outcome |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Hearing Process Outcome]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseForm_Click
- DeleteRec_Click
- NewRecord_Click
