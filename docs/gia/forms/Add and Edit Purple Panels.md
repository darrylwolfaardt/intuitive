# Form: Add and Edit Purple Panels

**Caption:** Add and Edit Purple Panelists  
**Record Source:** Purple Panels  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\gia\Forms\Frm Add and Edit Purple Panels.txt`

## Controls (25)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Purple Panel ID | TextBox | Purple Panel ID |
| Entrepreneur Company ID | ComboBox | Entrepreneur Company ID |
| Purple Panel Date | TextBox | Purple Panel Date |
| Label32 | Label | - |
| Average Score | TextBox | Average Score |
| Label36 | Label | - |
| CompanyText | TextBox | =[Entrepreneur Company ID].[Column](1) |
| CompanyTextLabel | Label | - |
| SubFrm Purple Panelists | Subform | - |
| Rubric ID | ComboBox | Rubric ID |
| Rubric ID Label | Label | - |
| Purple Panel Time | TextBox | Purple Panel Time |
| Purple Panel Time Label | Label | - |
| Purple Panel Status ID | ComboBox | Purple Panel Status ID |
| Purple Panel Status ID Label | Label | - |
| Total Score Percentage | TextBox | =IIf([Possible Score]=0,0,[Average Score]/[Possible Score]) |
| Total Score Percentage Label | Label | - |
| Possible Score | TextBox | Possible Score |
| Possible Score Label | Label | - |
| EP Division ID | TextBox | EP Division ID |
| EP Distribution Model ID | TextBox | EP Distribution Model ID |
| CloseForm | CommandButton | - |

## Subforms

- SubFrm

## Event Procedures

- CloseFOrm_Click
- Form_Close
- Form_Open
