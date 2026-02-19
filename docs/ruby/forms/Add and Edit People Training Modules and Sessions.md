# Form: Add and Edit People Training Modules and Sessions

**Caption:** Add and Edit Training Modules  
**Record Source:** Unbound  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit People Training Modules and Sessions.txt`

## Controls (40)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Calibri | Label | - |
| Calibri | CommandButton | - |
| Calibri | TextBox | - |
| Calibri | ListBox | - |
| Calibri | ComboBox | - |
| Calibri | ToggleButton | - |
| Label76 | Label | - |
| TheID | TextBox | - |
| Course Name | TextBox | - |
| Training Version | TextBox | =[Job Code Training Module ID].[Column](5) |
| Training Version Label | Label | - |
| Quiz Score | TextBox | - |
| Quiz Score Label | Label | - |
| Assessment Score | TextBox | - |
| Assessment Score Label | Label | - |
| Date Scheduled | TextBox | - |
| Date Scheduled Label | Label | - |
| Job Code Training Module ID | ComboBox | - |
| Job Code Training Module ID Label | Label | - |
| People ID | TextBox | - |
| Module Name | TextBox | - |
| Date Completed | TextBox | - |
| Date Completed Label | Label | - |
| Display Training Version | TextBox | - |
| Display Training Version Label | Label | - |
| Display Job Code Training Module ID | ComboBox | - |
| Display Job Code Training Module ID Label | Label | - |
| People Training Module Status ID | ComboBox | - |
| Label195 | Label | - |
| Option103 | OptionButton | - |
| Label104 | Label | - |
| Option105 | OptionButton | - |
| Label106 | Label | - |
| Job Code Training Session ID | ComboBox | - |
| Job Code Training Session ID Label | Label | - |
| Display Job Code Training Session ID | ComboBox | - |
| Display Job Code Training Session ID Label | Label | - |
| CloseForm | CommandButton | - |
| SaveAndExit | CommandButton | - |
| SaveAndAdd | CommandButton | - |

## Event Procedures

- CloseForm_Click
- Form_Close
- Job_Code_Training_Module_ID_AfterUpdate
- Job_Code_Training_Session_ID_AfterUpdate
- SaveAndAdd_Click
- SaveAndExit_Click
- TrainingType_AfterUpdate
