# Form: Add and Edit Replacement Status

**Caption:** Add and Edit Replacement Status  
**Record Source:** ReplacementStatusLookup  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\garnet\Forms\Frm Add and Edit Replacement Status.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Replacement Status Label | Label | - |
| Replacement Status ID | TextBox | Replacement Status ID |
| Replacement Status | TextBox | Replacement Status |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY(Forms![Frm Add and Edit Replacement Status]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
