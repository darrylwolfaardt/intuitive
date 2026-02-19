# Form: Add and Edit Specific Efficacy Data

**Caption:** Add and Edit Specific Efficacy Data  
**Record Source:** Specific Efficacy Data LookUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Specific Efficacy Data.txt`

## Controls (12)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Selection Test Label | Label | - |
| Specific Efficacy Data ID | TextBox | Specific Efficacy Data ID |
| Specific Efficacy Data | TextBox | Specific Efficacy Data |
| DeleteRec | CommandButton | - |
| Grp | TextBox | Grp |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Specific Efficacy Data]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
