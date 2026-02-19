# Form: Add and Edit Ignition Custom Item

**Caption:** Add and Edit Ignition Custom Item  
**Record Source:** Ignition Custom Item LookUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Ignition Custom Item.txt`

## Controls (12)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Ignition Custom Item Label | Label | - |
| Ignition Custom Item ID | TextBox | Ignition Custom Item ID |
| Ignition Custom Item | TextBox | Ignition Custom Item |
| DeleteRec | CommandButton | - |
| Grp | TextBox | Grp |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Ignition Custom Item]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
