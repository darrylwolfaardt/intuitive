# Form: Add and Edit Guide Management Sessions

**Caption:** Add and Edit Guide Management  
**Record Source:** Guide Management  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Guide Management Sessions.txt`

## Controls (20)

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
| Guide Management ID | TextBox | Guide Management ID |
| Session Name | TextBox | Session Name |
| DeleteRec | CommandButton | - |
| Session Type | TextBox | Session Type |
| Number | TextBox | Number |
| Hours | TextBox | Hours |
| Sort Order | TextBox | Sort Order |
| Grp | TextBox | Grp |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Guide Management Sessions]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
