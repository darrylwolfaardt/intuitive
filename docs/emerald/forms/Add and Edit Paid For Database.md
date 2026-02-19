# Form: Add and Edit Paid For Database

**Caption:** Add and Edit Paid For Database  
**Record Source:** Paid For Database LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Paid For Database.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Contract Duration Label | Label | - |
| Paid For Database ID | TextBox | Paid For Database ID |
| Paid For Database | TextBox | Paid For Database |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Paid For Database]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
