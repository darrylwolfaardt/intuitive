# Form: Add and Edit Guiding Sessions

**Caption:** Add and Edit Guide Management  
**Record Source:** Guiding Sessions  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Guiding Sessions.txt`

## Controls (19)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Session Name Label | Label | - |
| Session Type Label | Label | - |
| Label22 | Label | - |
| Label23 | Label | - |
| Label25 | Label | - |
| Guiding Session ID | TextBox | Guiding Session ID |
| Session Name | TextBox | Session Name |
| DeleteRec | CommandButton | - |
| Number | TextBox | Number |
| Hours | TextBox | Hours |
| Sort Order | TextBox | Sort Order |
| Session Type | ComboBox | Session Type |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Guiding Sessions]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
