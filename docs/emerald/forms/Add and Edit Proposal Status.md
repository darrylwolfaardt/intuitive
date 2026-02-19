# Form: Add and Edit Proposal Status

**Caption:** Add and Edit Sales Brief Status  
**Record Source:** Proposal Status  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Proposal Status.txt`

## Controls (12)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Sales Brief Status Label | Label | - |
| Sort Order Label | Label | - |
| Proposal Status ID | TextBox | Proposal Status ID |
| Proposal Status | TextBox | Proposal Status |
| Sort Order | TextBox | Sort Order |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Proposal Status]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- NewRecord_Click
