# Form: Edit Job Code Pre Appointment Documents

**Caption:** Edit Job Code Pre Appointment Documents  
**Record Source:** Pre Appointment Document Categories  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Edit Job Code Pre Appointment Documents.txt`

## Controls (12)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Tahoma | Label | - |
| Tahoma | CommandButton | - |
| Tahoma | TextBox | - |
| Tahoma | ListBox | - |
| Tahoma | ComboBox | - |
| Label76 | TextBox | =\ |
| DocumentCategoryList | ListBox | - |
| DocumentCategoryList Label | Label | - |
| Label9 | Label | - |
| Pre Appointment Document Category ID | TextBox | Pre Appointment Document Category ID |
| SubFrm Job Code Pre Appointment Documents NOT in List | Subform | - |
| CloseForm | CommandButton | - |

## Subforms

- SubFrm

## Event Procedures

- CloseForm_Click
- DocumentCategoryList_AfterUpdate
- Form_Close
