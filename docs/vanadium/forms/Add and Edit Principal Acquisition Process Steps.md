# Form: Add and Edit Principal Acquisition Process Steps

**Caption:** Add and Edit Principal Acquisition Process Steps  
**Record Source:** Principal Acquisition Process Steps  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Principal Acquisition Process Steps.txt`

## Controls (16)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Principal Acquisition Process Step Label | Label | - |
| Sort Order Label | Label | - |
| Principal Acquisition Process Step ID | TextBox | Principal Acquisition Process Step ID |
| Principal Acquisition Process Step | TextBox | Principal Acquisition Process Step |
| DeleteRec | CommandButton | - |
| Sort Order | TextBox | Sort Order |
| Grp | TextBox | Grp |
| Text26 | TextBox | Default Step |
| nPrinciple Acquisition Process Step ID | TextBox | nPrincipal Acquisition Process Step ID |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Principal Acquisition Process Steps]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
- Sort_Order_AfterUpdate
