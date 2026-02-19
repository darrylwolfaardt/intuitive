# Form: Add and Edit Ignition Box Item

**Caption:** Add and Edit Baseline Audit  
**Record Source:** Ignition Box Item LookUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Ignition Box Item.txt`

## Controls (12)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Ignition Box Item Label | Label | - |
| Ignition Box Item ID | TextBox | Ignition Box Item ID |
| Ignition Box Item | TextBox | Ignition Box Item |
| DeleteRec | CommandButton | - |
| Grp | TextBox | Grp |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Ignition Box Item]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
