# Form: Edit Company Extra Sponsor Element

**Caption:** Entrepreneur Company Extra Sponsor Elements  
**Record Source:** Entrepreneur Company Extra Sponsor Elements  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\garnet\Forms\Frm Edit Company Extra Sponsor Element.txt`

## Controls (25)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Calibri | Label | - |
| Calibri | CommandButton | - |
| Calibri | TextBox | - |
| Calibri | ListBox | - |
| Calibri | ComboBox | - |
| Calibri | ToggleButton | - |
| Label76 | Label | - |
| DisplayCompanyName | TextBox | - |
| Entrepreneur Company ID | TextBox | Entrepreneur Company ID |
| Entrepreneur Company Extra Sponsor Element ID | TextBox | Entrepreneur Company Extra Sponsor Element ID |
| Principal Project Pillar Sponsor Element ID | ComboBox | Principal Project Pillar Sponsor Element ID |
| Principal Project Pillar Sponsor Element ID Label | Label | - |
| Extra Sponsorship Amount | TextBox | Extra Sponsorship Amount |
| Extra Sponsorship Amount Label | Label | - |
| ElementType | TextBox | =[Principal Project Pillar Sponsor Element ID].[Column](2) |
| ElementTypeLabel | Label | - |
| PaymentFrequency | TextBox | =[Principal Project Pillar Sponsor Element ID].[Column](4) |
| PaymentFrequencyLabel | Label | - |
| PaymentAmount | TextBox | =[Principal Project Pillar Sponsor Element ID].[Column](5) |
| PaymentAmountLabel | Label | - |
| Text148 | TextBox | =[SubFrm Entrepreneur Company Extra Sponsor Payments].[Form]![TotalPayments] |
| Label149 | Label | - |
| SubFrm Entrepreneur Company Extra Sponsor Payments | Subform | - |
| SubFrm Entrepreneur Company Extra Sponsor Payments Label | Label | - |
| CloseForm | CommandButton | - |

## Subforms

- SubFrm

## Event Procedures

- CloseFOrm_Click
- Form_BeforeInsert
- Form_Close
- Form_Open
