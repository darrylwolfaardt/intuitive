# Form: Add and Edit Proposal Type of Document

**Caption:** Add and Edit Proposal Type of Document  
**Record Source:** Proposal Type of Document LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Proposal Type of Document.txt`

## Controls (24)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Proposal Type of Document Label | Label | - |
| Proposal Max Production Time Label | Label | - |
| Proposal Max Turnaround Time Label | Label | - |
| Proposal Document Definition Label | Label | - |
| Proposal Type of Document ID | TextBox | Proposal Type of Document ID |
| DeleteRec | CommandButton | - |
| Proposal Type of Document | TextBox | Proposal Type of Document |
| Proposal Max Production Time | TextBox | Proposal Max Production Time |
| Proposal Max Turnaround Time | TextBox | Proposal Max Turnaround Time |
| Proposal Document Definition | TextBox | Proposal Document Definition |
| Option30 | OptionButton | - |
| Label31 | Label | - |
| Option32 | OptionButton | - |
| Label33 | Label | - |
| Proposal Max TAT | TextBox | Proposal Max TAT |
| Label35 | Label | - |
| Label36 | Label | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Proposal Type of Document]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
