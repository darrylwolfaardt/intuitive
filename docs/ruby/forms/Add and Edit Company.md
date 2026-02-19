# Form: Add and Edit Company

**Caption:** Add and Edit Applicant  
**Record Source:** Companies  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit Company.txt`

## Controls (65)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Calibri | Label | - |
| Calibri | CommandButton | - |
| Calibri | TextBox | - |
| Calibri | ListBox | - |
| Calibri | ComboBox | - |
| Calibri | ToggleButton | - |
| Company ID | TextBox | Company ID |
| Physical Address 1 | TextBox | Physical Address 1 |
| Physical Address 1 Label | Label | - |
| Physical Address 2 | TextBox | Physical Address 2 |
| Physical Address 2 Label | Label | - |
| Physical Suburb | TextBox | Physical Suburb |
| Physical Suburb Label | Label | - |
| Physical Postal Code | TextBox | Physical Postal Code |
| Physical Postal Code Label | Label | - |
| Company Name | TextBox | Company Name |
| Company Name Label | Label | - |
| Company Trading Name | TextBox | Company Trading Name |
| Company Trading Name Label | Label | - |
| Label151 | Label | - |
| Physical Province | ComboBox | Physical Province |
| Physical Province Label | Label | - |
| Postal Address 1 | TextBox | Postal Address 1 |
| Postal Address 1 Label | Label | - |
| Postal Address 2 | TextBox | Postal Address 2 |
| Postal Address 2 Label | Label | - |
| Postal Code | TextBox | Postal Code |
| Postal Code Label | Label | - |
| Label170 | Label | - |
| Postal Province | ComboBox | Postal Province |
| Postal Province Label | Label | - |
| Physical Country | ComboBox | Physical Country |
| Physical Country Label | Label | - |
| Postal Country | ComboBox | Postal Country |
| Postal Country Label | Label | - |
| CopyStreetAddress | CommandButton | - |
| Company Registration Number | TextBox | Company Registration Number |
| Company Registration Number Label | Label | - |
| VAT Number | TextBox | VAT Number |
| VAT Number Label | Label | - |
| PAYE Reference Number | TextBox | PAYE Reference Number |
| PAYE Reference Number Label | Label | - |
| Physical City | TextBox | Physical City |
| Physical City Label | Label | - |
| Postal City | TextBox | Postal City |
| Postal City Label | Label | - |
| COIDA Reference Number | TextBox | COIDA Reference Number |
| COIDA Reference Number Label | Label | - |
| UIF Reference Number | TextBox | UIF Reference Number |
| UIF Reference Number Label | Label | - |
| UIF Telephone Number | TextBox | UIF Telephone Number |
| UIF Telephone Number Label | Label | - |
| SDL Number | TextBox | SDL Number |
| SDL Number Label | Label | - |
| UIF Contact Person | ComboBox | UIF Contact Person |
| UIF Contact Person Label | Label | - |
| UIF COntact Email | TextBox | =[UIF Contact Person].[Column](2) |
| Label252 | Label | - |
| UIF COntact ID Number | TextBox | =[UIF Contact Person].[Column](3) |
| Label254 | Label | - |
| Employee Number Prefix | TextBox | Employee Number Prefix |
| Employee Number Prefix Label | Label | - |
| Employee Number Length | TextBox | Employee Number Length |
| Employee Number Length Label | Label | - |
| CloseForm | CommandButton | - |

## Event Procedures

- CloseForm_Click
- CopyStreetAddress_Click
- Form_Close
