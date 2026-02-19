# Form: Add and Edit Principal Retention Process Steps

**Caption:** Add and Edit Principal Retention Process Steps  
**Record Source:** Principal Retention Process Steps  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Principal Retention Process Steps.txt`

## Controls (16)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Principal Retention Process Step Label | Label | - |
| Sort Order Label | Label | - |
| Principal Retention Process Step ID | TextBox | Principal Retention Process Step ID |
| Principal Retention Process Step | TextBox | Principal Retention Process Step |
| DeleteRec | CommandButton | - |
| Sort Order | TextBox | Sort Order |
| Grp | TextBox | Grp |
| Text26 | TextBox | Default Step |
| Text28 | TextBox | nPrincipal Retention Process Step ID |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Principal Retention Process Steps]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
- Sort_Order_AfterUpdate
