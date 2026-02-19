# Form: Add and Edit Principal Journey Steps

**Caption:** Add and Edit Principal Journey Steps  
**Record Source:** Principal Journey Steps  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Principal Journey Steps.txt`

## Controls (16)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Principal Journey Step Label | Label | - |
| Sort Order Label | Label | - |
| Principal Journey Step ID | TextBox | Principal Journey Step ID |
| Principal Journey Step | TextBox | Principal Journey Step |
| DeleteRec | CommandButton | - |
| Sort Order | TextBox | Sort Order |
| Grp | TextBox | Grp |
| Text28 | TextBox | Default Step |
| Text30 | TextBox | nPrincipal Journey Step ID |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Principal Journey Steps]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
- Sort_Order_AfterUpdate
