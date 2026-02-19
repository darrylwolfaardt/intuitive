# Form: Add Company Monthly Billing

**Caption:** Add and Edit Principal  
**Record Source:** Entrepreneur Company Monthly Billings  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\garnet\Forms\Frm Add Company Monthly Billing.txt`

## Controls (24)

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
| BBBEE Pillar | TextBox | =[Entrepreneur Company Principal Project ID].[Column](4) |
| Label104 | Label | - |
| Billing Amount | TextBox | Billing Amount |
| Billing Amount Label | Label | - |
| CompanyName | TextBox | - |
| CompanyNameLabel | Label | - |
| Principal Project Pillar ID | TextBox | Principal Project Pillar ID |
| Programme Yr | TextBox | =[Entrepreneur Company Principal Project ID].[Column](3) |
| Label105 | Label | - |
| CloseForm | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- Entrepreneur_Company_Principal_Project_ID_AfterUpdate
- Form_Close
