# Form: Add and Edit Progress Category

**Caption:** Add and Edit Progress Category  
**Record Source:** ProgressCategory  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Progress Category.txt`

## Controls (17)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Progress Category Label | Label | - |
| Label13 | Label | - |
| Label14 | Label | - |
| Label20 | Label | - |
| Progress Category ID | TextBox | Progress Category ID |
| Progress Category | TextBox | Progress Category |
| DeleteRec | CommandButton | - |
| Last Modified By | TextBox | Last Modified By |
| Date Modified | TextBox | Date Modified |
| Sort Order | TextBox | Sort Order |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Progress Category]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- Form_BeforeUpdate
- NewRecord_Click
