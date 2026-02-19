# Form: Reports Single Date Division Dialog

**Caption:** Reports Date Dialog  
**Record Source:** Unbound  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Reports Single Date Division Dialog.txt`

## Controls (9)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| OKButton | CommandButton | - |
| CancelButton | CommandButton | - |
| StartDate | TextBox | - |
| Label12 | Label | - |
| Division | ComboBox | - |
| Member_Label | Label | - |
| InstructionLabel | Label | - |
| 48Hours | TextBox | =MoveWD([StartDate],-2) |

## Event Procedures

- OKButton_Click
- CancelButton_Click
