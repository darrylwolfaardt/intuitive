# Form: Add and Edit Sales Brief Status

**Caption:** Add and Edit Sales Brief Status  
**Record Source:** Sales Brief Status  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Sales Brief Status.txt`

## Controls (10)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Sales Brief Status Label | Label | - |
| Sales Brief Status ID | TextBox | Sales Brief Status ID |
| Sales Brief Status | TextBox | Sales Brief Status |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Sales Brief Status]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- NewRecord_Click
