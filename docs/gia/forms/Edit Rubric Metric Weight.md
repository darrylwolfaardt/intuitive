# Form: Edit Rubric Metric Weight

**Caption:** Metric List  
**Record Source:** Rubric Metric Templates  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\gia\Forms\Frm Edit Rubric Metric Weight.txt`

## Controls (13)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Tahoma | Label | - |
| Tahoma | CommandButton | - |
| Tahoma | TextBox | - |
| Tahoma | ListBox | - |
| Tahoma | ComboBox | - |
| Label76 | Label | - |
| Rubric | TextBox | =[Metric ID].[Column](1) |
| Rubric Label | Label | - |
| Rubric Metric Template ID | TextBox | Rubric Metric Template ID |
| Metric ID | ComboBox | Metric ID |
| Metric Weight | TextBox | Metric Weight |
| Metric Weight Label | Label | - |
| CloseForm | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- Form_Close
