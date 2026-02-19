# Form: Edit VA Pack Audit Status

**Caption:** Edit VA Pack Audit  
**Record Source:** Unbound  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\audit\Forms\Frm Edit VA Pack Audit Status.txt`

## Controls (17)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| TopLabel | TextBox | - |
| Entrepreneur Company Principal Project ID | TextBox | - |
| New Status Note | TextBox | - |
| New Status Note Label | Label | - |
| VA Pack Audit Status ID | ComboBox | - |
| VA Pack Audit Status ID_Label | Label | - |
| SubFrm VA Pack Audit Status History | Subform | - |
| SubFrm VA Pack Audit Status History Label | Label | - |
| SubFrm VA Pack Audit Score Detail | Subform | - |
| CurrentScore | TextBox | =[SubFrm VA Pack Audit Score Detail].[Form]![TotalActualScore]/[SubFrm VA Pack A |
| CurrentScore Label | Label | - |
| TotalPossibleScore | TextBox | =[SubFrm VA Pack Audit Score Detail].[Form]![TotalPossibleScore] |
| TotalActualScore | TextBox | =[SubFrm VA Pack Audit Score Detail].[Form]![TotalActualScore] |
| CloseForm | CommandButton | - |
| SaveIt | CommandButton | - |

## Subforms

- SubFrm
- SubFrm

## Event Procedures

- CloseForm_Click
- Form_Close
- Form_Open
- New_Status_Note_AfterUpdate
- SaveIt_Click
- SubFrm_VA_Pack_Audit_Score_Detail_Enter
- VA_Pack_Audit_Status_ID_AfterUpdate
