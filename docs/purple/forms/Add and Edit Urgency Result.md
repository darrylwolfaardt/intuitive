# Form: Add and Edit Urgency Result

**Caption:** Add and Edit Urgency Result  
**Record Source:** UrgencyResultLookup  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Urgency Result.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Urgency Result Label | Label | - |
| Urgency Result ID | TextBox | Urgency Result ID |
| Urgency Result | TextBox | Urgency Result |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Urgency Result]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
