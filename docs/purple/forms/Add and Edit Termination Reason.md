# Form: Add and Edit Termination Reason

**Caption:** Add and Edit Termination Reason  
**Record Source:** TerminationReason  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Termination Reason.txt`

## Controls (19)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Termination Reason Label | Label | - |
| Label11 | Label | - |
| Label13 | Label | - |
| Label14 | Label | - |
| Text for External Use Label | Label | - |
| Termination Reason ID | TextBox | Termination Reason ID |
| Termination Reason | TextBox | Termination Reason |
| DeleteRec | CommandButton | - |
| Active | CheckBox | Active |
| Last Modified By | TextBox | Last Modified By |
| Date Modified | TextBox | Date Modified |
| Text for External Use | TextBox | Text for External Use |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Termination Reason]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- Form_BeforeUpdate
- NewRecord_Click
