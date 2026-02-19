# Form: Reports Single Date Dialog

**Caption:** Reports Date Dialog  
**Record Source:** Unbound  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Reports Single Date Dialog.txt`

## Controls (6)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| OKButton | CommandButton | - |
| CancelButton | CommandButton | - |
| StartDate | TextBox | - |
| Label12 | Label | - |
| 48Hours | TextBox | =MoveWD([StartDate],-2) |

## Event Procedures

- OKButton_Click
- CancelButton_Click
