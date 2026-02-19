# Form: Reports Time To Fill Dialog

**Caption:** Reports Company Dialog  
**Record Source:** SELECT DISTINCT [Job Codes].[Job ID], [Job Codes].Job FROM [Job Codes];   
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Reports Time To Fill Dialog.txt`

## Controls (10)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| OKButton | CommandButton | - |
| CancelButton | CommandButton | - |
| Job ID | ComboBox | - |
| Company ID_Label | Label | - |
| Start Date | TextBox | - |
| Label28 | Label | - |
| Label38 | Label | - |
| Position Status ID | ComboBox | - |
| Label40 | Label | - |

## Event Procedures

- OKButton_Click
- CancelButton_Click
