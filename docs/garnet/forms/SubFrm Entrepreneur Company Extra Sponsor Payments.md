# Form: SubFrm Entrepreneur Company Extra Sponsor Payments

**Caption:** Entrepreneur Company Extra Sponsor Payments  
**Record Source:** Entrepreneur Company Extra Sponsor Payments  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\garnet\Forms\SubFrm Entrepreneur Company Extra Sponsor Payments.txt`

## Controls (10)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Payment Date Label | Label | - |
| Payment Amount Label | Label | - |
| Entrepreneur Company Extra Sponsor Payment ID | TextBox | Entrepreneur Company Extra Sponsor Payment ID |
| Entrepreneur Company Extra Sponsor Element ID | TextBox | Entrepreneur Company Extra Sponsor Element ID |
| DeleteRec | CommandButton | - |
| Payment Date | TextBox | Payment Date |
| Payment Amount | TextBox | Payment Amount |
| TotalPayments | TextBox | =Sum([Payment Amount]) |

## Event Procedures

- DeleteRec_Click
