# Form: Add and Edit Where Ceremony Held

**Caption:** Add and Edit Where Ceremony Held  
**Record Source:** Where Ceremony Held LookUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Where Ceremony Held.txt`

## Controls (12)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Where Ceremony Held Label | Label | - |
| Where Ceremony Held ID | TextBox | Where Ceremony Held ID |
| Where Ceremony Held | TextBox | Where Ceremony Held |
| DeleteRec | CommandButton | - |
| Grp | TextBox | Grp |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Where Ceremony Held]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
