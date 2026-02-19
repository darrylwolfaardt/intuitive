# Form: Add and Edit Proposal Lost Reason

**Caption:** Add and Edit Proposal Lost Reason  
**Record Source:** Proposal Lost Reason LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Proposal Lost Reason.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Proposal Lost Reason Label | Label | - |
| Proposal Lost Reason ID | TextBox | Proposal Lost Reason ID |
| Proposal Lost Reason | TextBox | Proposal Lost Reason |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Proposal Lost Reason]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
