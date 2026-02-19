# Form: Add and Edit Feasibility Study Length

**Caption:** Add and Edit Feasibility Study Length  
**Record Source:** Feasibility Study Length LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Feasibility Study Length.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Feasibility Study Length Label | Label | - |
| Feasibility Study Length ID | TextBox | Feasibility Study Length ID |
| Feasibility Study Length | TextBox | Feasibility Study Length |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Feasibility Study Length]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
