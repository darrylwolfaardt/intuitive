# Form: Monthly Billings Date Dialog

**Caption:** Monthly Billings Date Dialog  
**Record Source:** Unbound  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\garnet\Forms\Frm Monthly Billings Date Dialog.txt`

## Controls (7)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| OKButton | CommandButton | - |
| CancelButton | CommandButton | - |
| Billing Date | TextBox | - |
| Ignition Date Label | Label | - |
| Billing Month | TextBox | =Month([Billing Date]) |
| Billing Year | TextBox | =Year([Billing Date]) |

## Event Procedures

- OKButton_Click
- CancelButton_Click
