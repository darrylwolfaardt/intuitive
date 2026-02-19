# Form: Add and Edit Grievance Process Outcome

**Caption:** Add and Edit Grievance Process Outcome  
**Record Source:** Grievance Process Outcome LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit Grievance Process Outcome.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Grievance Process Outcome Label | Label | - |
| Grievance Process Outcome ID | TextBox | Grievance Process Outcome ID |
| Grievance Process Outcome | TextBox | Grievance Process Outcome |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Grievance Process Outcome]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseForm_Click
- DeleteRec_Click
- NewRecord_Click
