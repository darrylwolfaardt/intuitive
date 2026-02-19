# Form: Add and Edit Contract Type

**Caption:** Add and Edit Contact Type  
**Record Source:** Contract Type LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Contract Type.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Contract Type Label | Label | - |
| Contract Type ID | TextBox | Contract Type ID |
| Contract Type | TextBox | Contract Type |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Contract Type]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
