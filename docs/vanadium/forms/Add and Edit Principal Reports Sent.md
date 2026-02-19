# Form: Add and Edit Principal Reports Sent

**Caption:** Add and Edit Principal Reports Sent  
**Record Source:** Principal Reports Sent Lookup  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Principal Reports Sent.txt`

## Controls (16)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Principal Reports Sent Detail Label | Label | - |
| Principal Reports Sent Label | Label | - |
| Sort Order Label | Label | - |
| Principal Reports Sent ID | TextBox | Principal Reports Sent ID |
| Principal Reports Sent Detail | TextBox | Principal Reports Sent Detail |
| DeleteRec | CommandButton | - |
| Principal Reports Sent | TextBox | Principal Reports Sent |
| Sort Order | TextBox | Sort Order |
| Grp | TextBox | Grp |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Principal Reports Sent]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
