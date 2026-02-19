# Form: Filled Position Report Dialog

**Caption:** Filled Position Report Dialog  
**Record Source:** Unbound  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Filled Position Report Dialog.txt`

## Controls (9)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| OKButton | CommandButton | - |
| CancelButton | CommandButton | - |
| Position ID | ComboBox | - |
| Filled Position_Label | Label | - |
| PayPoint | TextBox | =[Position ID].[Column](2) |
| Label20 | Label | - |
| FilledBy | TextBox | =[Position ID].[Column](3) |
| Label22 | Label | - |

## Event Procedures

- OKButton_Click
- CancelButton_Click
