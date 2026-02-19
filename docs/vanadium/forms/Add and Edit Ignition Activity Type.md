# Form: Add and Edit Ignition Activity Type

**Caption:** Add and Edit Ignition Activity Type  
**Record Source:** Ignition Activity Type LookUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Ignition Activity Type.txt`

## Controls (12)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Ignition Session Type Label | Label | - |
| Baseline Audit ID | TextBox | Ignition Session Type ID |
| Ignition Session Type | TextBox | Ignition Session Type |
| DeleteRec | CommandButton | - |
| Grp | TextBox | Grp |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Ignition Activity Type]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
