# Form: Add and Edit Company Programme Year

**Caption:** Edit Programme Year  
**Record Source:** Entrepreneur Company Programme Years  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\garnet\Forms\Frm Add and Edit Company Programme Year.txt`

## Controls (63)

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
| Programme Year | ComboBox | Programme Year |
| Programme Year Label | Label | - |
| Contract Start Date | TextBox | Contract Start Date |
| Contract Start Date Label | Label | - |
| Company Programme Year Status ID | ComboBox | Company Programme Year Status ID |
| Company Programme Year Status Text | TextBox | =[Company Programme Year Status ID].[Column](1) |
| Company Status Text Label | Label | - |
| EditProgrammeYearStatus | CommandButton | - |
| Status Modified By | TextBox | Status Modified By |
| Label92 | Label | - |
| Date Status Changed | TextBox | Date Status Changed |
| Label98 | Label | - |
| Entrepreneur Company Programme Years ID | TextBox | Entrepreneur Company Programme Years ID |
| Product ID | ComboBox | Product ID |
| Product ID Label | Label | - |
| Non Graduate Reason ID | ComboBox | Non Graduate Reason ID |
| Non Graduate Reason Text | TextBox | =[Non Graduate Reason ID].[Column](1) |
| Label112 | Label | - |
| Total Programme Amount | TextBox | Total Programme Amount |
| Total Programme Amount Label | Label | - |
| Committment Fee | TextBox | Committment Fee |
| Committment Fee Label | Label | - |
| Monthly or Annually | ComboBox | Monthly or Annually |
| Monthly or Annually Label | Label | - |
| Strategic or Nonstrategic | ComboBox | Strategic or Nonstrategic |
| Strategic or Nonstrategic Label | Label | - |
| Ignition Date | TextBox | Ignition Date |
| Ignition Date Label | Label | - |
| SubFrm Edit Company Principal Project | Subform | - |
| SubFrm Edit Company Principal Project Label | Label | - |
| TotalAllocated | TextBox | =[SubFrm Edit Company Principal Project].[Form]![TotalAllocatedAmt] |
| Label384 | Label | - |
| AmtNeeded | TextBox | =[Total Programme Amount]-[TotalAllocated] |
| Label386 | Label | - |
| AddPrincipalProject | CommandButton | - |
| Committment Fee Invoiced | CheckBox | Committment Fee Invoiced |
| Committment Fee Invoiced Label | Label | - |
| Certificate Number | TextBox | Certificate Number |
| Certificate Number Label | Label | - |
| Certificate Printed | CheckBox | Certificate Printed |
| Certificate Printed Label | Label | - |
| Total Selection Fee | TextBox | Total Selection Fee |
| Total Selection Fee Label | Label | - |
| TotSelection | TextBox | =[SubFrm Edit Company Principal Project].[Form]![TotalSelection] |
| Label137 | Label | - |
| SelecitonAmtNeeded | TextBox | =[Total Selection Fee]-[TotSelection] |
| Label139 | Label | - |
| Break Start Date | TextBox | Break Start Date |
| Label141 | Label | - |
| Primary Tenant Label | Label | - |
| Secondary Tenant Label | Label | - |
| Combo144 | ComboBox | Primary Tenant |
| Combo146 | ComboBox | Secondary Tenant |
| CloseForm | CommandButton | - |

## Subforms

- SubFrm
- SubFrm

## Event Procedures

- AddPrincipalProject_Click
- CloseFOrm_Click
- Contract_Start_Date_AfterUpdate
- EditProgrammeYearStatus_Click
- Form_BeforeInsert
- Form_Close
- Form_Open
- Programme_Year_AfterUpdate
- Total_Programme_Amount_AfterUpdate
