# Form: Add Application

**Caption:** Add and Edit Position  
**Record Source:** Applications  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Add Application.txt`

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
| Application Date | TextBox | Application Date |
| Application Date Label | Label | - |
| People ID | ComboBox | People ID |
| Position ID | ComboBox | Position ID |
| Position ID Label | Label | - |
| How Heard About Position | ComboBox | How Heard About Position |
| How Heard About Position Label | Label | - |
| Application ID | TextBox | Application ID |
| Considerations | TextBox | Application Notes |
| Considerations Label | Label | - |
| Application Status ID | ComboBox | Application Status ID |
| PersonDisplay | TextBox | =[People ID].[Column](1) |
| PersonDisplayLabel | Label | - |
| EditApplicant | CommandButton | - |
| Date Status Changed | TextBox | Date Status Changed |
| Status Modified By | TextBox | Last Modified By |
| SubFrm Application Considerations | Subform | - |
| CloseForm | CommandButton | - |

## Subforms

- SubFrm

## Event Procedures

- CloseForm_Click
- EditApplicant_Click
- Form_BeforeInsert
- Form_Close
