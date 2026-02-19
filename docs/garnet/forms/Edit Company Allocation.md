# Form: Edit Company Allocation

**Caption:** Edit Company Allocation  
**Record Source:** Entrepreneur Company  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\garnet\Forms\Frm Edit Company Allocation.txt`

## Controls (38)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Calibri | Label | - |
| Calibri | CommandButton | - |
| Calibri | TextBox | - |
| Calibri | ListBox | - |
| Calibri | ComboBox | - |
| Calibri | ToggleButton | - |
| Label76 | Label | - |
| EditCompany | CommandButton | - |
| Entrepreneur Company ID | TextBox | Entrepreneur Company ID |
| Company Name | TextBox | Company Name |
| Company Name Label | Label | - |
| Ring Fencing | CheckBox | Ring Fencing |
| Label381 | Label | - |
| Company Status ID | ComboBox | Company Status ID |
| Company Status Text | TextBox | =[Company Status ID].[Column](1) |
| Company Status Text Label | Label | - |
| PrincipalProjectList | ListBox | - |
| Label89 | Label | - |
| EditCompanyStatus | CommandButton | - |
| Status Modified By | TextBox | Status Modified By |
| Label92 | Label | - |
| Date Status Changed | TextBox | Date Status Changed |
| Label98 | Label | - |
| Company Delivery Location ID | ComboBox | Company Delivery Location ID |
| Delivery Location ID Label | Label | - |
| Label9 | Label | - |
| Override Status Rules | CheckBox | Override Status Rules |
| Override Status Rules Label | Label | - |
| AddProgrammeYear | CommandButton | - |
| ExtraSponsorList | ListBox | - |
| Label119 | Label | - |
| AddExtraSponsor | CommandButton | - |
| Label121 | Label | - |
| List123 | ListBox | - |
| Label124 | Label | - |
| Command125 | CommandButton | - |
| Label126 | Label | - |
| CloseForm | CommandButton | - |

## Subforms

- SubFrm

## Event Procedures

- AddExtraSponsor_Click
- AddProgrammeYear_Click
- CloseFOrm_Click
- Company_Delivery_Location_ID_AfterUpdate
- EditCompany_Click
- EditCompanyStatus_Click
- ExtraSponsorList_DblClick
- ExtraSponsorList_KeyDown
- Form_Close
- Form_Open
- PrincipalProjectList_DblClick
- PrincipalProjectList_KeyDown
