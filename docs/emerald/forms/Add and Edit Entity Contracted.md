# Form: Add and Edit Entity Contracted

**Caption:** Add and Edit Distribution Model Type  
**Record Source:** Entity Contracted LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Entity Contracted.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Entity Contracted Label | Label | - |
| Entity Contracted ID | TextBox | Entity Contracted ID |
| DeleteRec | CommandButton | - |
| Entity Contracted | TextBox | Entity Contracted |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Entity Contracted]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
