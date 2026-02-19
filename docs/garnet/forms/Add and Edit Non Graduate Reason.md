# Form: Add and Edit Non Graduate Reason

**Caption:** Add and Edit Non Graduate Reason  
**Record Source:** NonGraduateReason  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\garnet\Forms\Frm Add and Edit Non Graduate Reason.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Non Graduate Reason Label | Label | - |
| Non Graduate Reason ID | TextBox | Non Graduate Reason ID |
| Non Graduate Reason | TextBox | Non Graduate Reason |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY(Forms![Frm Add and Edit Non Graduate Reason]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
