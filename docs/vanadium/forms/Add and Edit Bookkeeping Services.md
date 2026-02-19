# Form: Add and Edit Bookkeeping Services

**Caption:** Add and Edit Bookkeeping Services  
**Record Source:** Bookkeeping Services LookUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Bookkeeping Services.txt`

## Controls (12)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Bookkeeping Services Label | Label | - |
| Bookkeeping Services ID | TextBox | Bookkeeping Services ID |
| Bookkeeping Services | TextBox | Bookkeeping Services |
| DeleteRec | CommandButton | - |
| Grp | TextBox | Grp |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Bookkeeping Services]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
