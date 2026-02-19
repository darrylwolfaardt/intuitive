# Form: Edit Company Monthly Billing

**Caption:** Add and Edit Principal  
**Record Source:** Entrepreneur Company Monthly Billings  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\garnet\Forms\Frm Edit Company Monthly Billing.txt`

## Controls (19)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Calibri | Label | - |
| Calibri | CommandButton | - |
| Calibri | TextBox | - |
| Calibri | ListBox | - |
| Calibri | ComboBox | - |
| Calibri | ToggleButton | - |
| Label76 | Label | - |
| Entrepreneur Company Billings ID | TextBox | Entrepreneur Company Billings ID |
| Billing Date | TextBox | Billing Date |
| Billing Date Label | Label | - |
| Entrepreneur Company Principal Project ID | ComboBox | Entrepreneur Company Principal Project ID |
| Entrepreneur Company Principal Project ID Label | Label | - |
| Billing Description | TextBox | Billing Description |
| Billing Description Label | Label | - |
| BBBEE Pillar | TextBox | =[Entrepreneur Company Principal Project ID].[Column](1) |
| Label104 | Label | - |
| Billing Amount | TextBox | Billing Amount |
| Billing Amount Label | Label | - |
| CloseForm | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- Form_Close
