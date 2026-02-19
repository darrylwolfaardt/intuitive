# Form: Edit Purple Panel Convener Summary

**Caption:** Frm Edit Purple Panel Convener Summary  
**Record Source:** Purple Panels  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\gia\Forms\Frm Edit Purple Panel Convener Summary.txt`

## Controls (60)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Calibri | Label | - |
| Calibri | CommandButton | - |
| Calibri | TextBox | - |
| Calibri | ComboBox | - |
| Label10 | Label | - |
| Rubric ID | ComboBox | Rubric ID |
| Rubric ID Label | Label | - |
| Purple Panel Status ID | ComboBox | Purple Panel Status ID |
| Purple Panel Status ID Label | Label | - |
| SubmittedLabel | Label | - |
| Average Score | TextBox | Average Score |
| Average Score Label | Label | - |
| Total Score Percentage | TextBox | =IIf([Possible Score]=0,0,Round(([Average Score]/[Possible Score])+0.000001,2)) |
| Total Score Percentage Label | Label | - |
| Panelist 1 Score Percentage | TextBox | =IIf([Possible Score]=0,0,Round(([Panelist 1 Score]/[Possible Score])+0.000001,2 |
| Panelist 1 Score Label | Label | - |
| Panelist 2 Score Percentage | TextBox | =IIf([Possible Score]=0,0,Round(([Panelist 2 Score]/[Possible Score])+0.000001,2 |
| Panelist 2 Score Label | Label | - |
| Panelist 3 Score Percentage | TextBox | =IIf([Possible Score]=0,0,Round(([Panelist 3 Score]/[Possible Score])+0.000001,2 |
| Panelist 3 Score Label | Label | - |
| Possible Score | TextBox | Possible Score |
| Possible Score Label | Label | - |
| Adjusted Average Score | TextBox | Adjusted Average Score |
| Adjusted Average Score Label | Label | - |
| Adjusted Total Score Percentage | TextBox | =IIf([Possible Score]=0,0,Round(([Adjusted Average Score]/[Possible Score])+0.00 |
| Adjusted Total Score Percentage Label | Label | - |
| AdjustScore | CommandButton | - |
| Panelist 1 Score | TextBox | - |
| Panelist 2 Score | TextBox | - |
| Panelist 3 Score | TextBox | - |
| Personal Guide Failled It Label | Label | - |
| Submitted | CheckBox | Submitted |
| Entrepreneur Company ID | TextBox | Entrepreneur Company ID |
| Reason for Score Adjustment | TextBox | Reason for Score Adjustment |
| Reason for Score Adjustment Label | Label | - |
| Option67 | OptionButton | - |
| Label68 | Label | - |
| Option69 | OptionButton | - |
| Label70 | Label | - |
| Panelist1 | ToggleButton | - |
| Panelist2 | ToggleButton | - |
| Panelist3 | ToggleButton | - |
| Box106 | Rectangle | - |
| Label107 | Label | - |
| Panelist 1 ID | TextBox | - |
| Panelist 2 ID | TextBox | - |
| Panelist 3 ID | TextBox | - |
| Purple Panel ID | TextBox | Purple Panel ID |
| Strengths Summary | TextBox | Strengths Summary |
| Strengths Summary Label | Label | - |
| Developmental Areas Summary | TextBox | Developmental Areas Summary |
| Developmental Areas Summary Label | Label | - |
| Label117 | Label | - |
| Panel Feedback to COO | TextBox | Panel Feedback to COO |
| Panel Feedback to COO Label | Label | - |
| EP Division ID | TextBox | EP Division ID |
| EP Distribution Model ID | TextBox | EP Distribution Model ID |
| CloseForm | CommandButton | - |
| SubmitFinalPanel | CommandButton | - |
| CopyStrengthsDevAreas | CommandButton | - |

## Event Procedures

- AdjustScore_Click
- CloseFOrm_Click
- CopyStrengthsDevAreas_Click
- Form_Close
- Form_Open
- Panelist1_Click
- Panelist2_Click
- Panelist3_Click
- SubmitFinalPanel_Click
- Suitabe_for_Recommended_Programme_AfterUpdate
