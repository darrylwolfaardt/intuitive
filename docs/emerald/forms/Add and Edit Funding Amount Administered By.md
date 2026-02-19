# Form: Add and Edit Funding Amount Administered By

**Caption:** Add and Edit Funding Solution  
**Record Source:** Funding Amount Administered By LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Funding Amount Administered By.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Funding Amount Administered By Label | Label | - |
| Funding Amount Administered By ID | TextBox | Funding Amount Administered By ID |
| Funding Amount Administered By | TextBox | Funding Amount Administered By |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Funding Amount Administered By]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
