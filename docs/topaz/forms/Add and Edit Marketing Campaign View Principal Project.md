# Form: Add and Edit Marketing Campaign View Principal Project

**Caption:** Add and Edit Marketing Campaign View Principal Project  
**Record Source:** Principal Projects  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\topaz\Forms\Frm Add and Edit Marketing Campaign View Principal Project.txt`

## Controls (37)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Calibri | Label | - |
| Calibri | CommandButton | - |
| Calibri | TextBox | - |
| Calibri | ListBox | - |
| Calibri | ComboBox | - |
| Calibri | ToggleButton | - |
| Label76 | Label | - |
| Label87 | TextBox | =[Principal ID].[Column](1) |
| Project Name | TextBox | Project Name |
| Label66 | Label | - |
| SubFrm Principal Projects | Subform | - |
| SubFrm Principal Projects Label | Label | - |
| Principal Project ID | TextBox | Principal Project ID |
| Brief Date | TextBox | Brief Date |
| Brief DateLabel | Label | - |
| Principal Project Status ID | ComboBox | Principal Project Status ID |
| Label114 | Label | - |
| SubFrm Principal Project Products Sold | Subform | - |
| Solutions Architect | ComboBox | Solutions Architect |
| Solutions Architect_Label | Label | - |
| Version Number | TextBox | Version Number |
| Label125 | Label | - |
| Principal ID | ComboBox | Principal ID |
| Standard Marketing Budget | TextBox | Standard Marketing Budget |
| Label77 | Label | - |
| Additional Marketing Costs | TextBox | Additional Marketing Costs |
| Label129 | Label | - |
| Marketing Contact Name Label | Label | - |
| Marketing Contact Phone Label | Label | - |
| Marketing Contact Email Label | Label | - |
| Marketing Contact Name | TextBox | =[Principal ID].[Column](2) |
| Marketing Contact Phone | TextBox | =[Principal ID].[Column](4) |
| SubFrm Principal Project Marketing Campaign | Subform | - |
| Marketing Contact Email | TextBox | =[Principal ID].[Column](3) |
| Total Marketing Budget | TextBox | =IIf(IsNull([Standard Marketing Budget]),0,[Standard Marketing Budget])+IIf(IsNu |
| Label133 | Label | - |
| CloseForm | CommandButton | - |

## Subforms

- SubFrm
- SubFrm
- SubFrm

## Event Procedures

- CloseFOrm_Click
- Form_Close
- Form_Open
