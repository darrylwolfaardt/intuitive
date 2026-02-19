# Form: ZZZ Save Frm Edit Purple Panel Convener Summary

**Caption:** Frm Edit Purple Panel Convener Summary  
**Record Source:** Purple Panels  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\gia\Forms\ZZZ Save Frm Edit Purple Panel Convener Summary.txt`

## Controls (50)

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
| Total Score Percentage | TextBox | =IIf([Possible Score]=0,0,[Average Score]/[Possible Score]) |
| Total Score Percentage Label | Label | - |
| SubFrm Display Purple Panelist Score and Summary Panelist 1 | Subform | - |
| SubFrm Display Purple Panelist Score and Summary Panelist 2 | Subform | - |
| SubFrm Display Purple Panelist Score and Summary Panelist 3 | Subform | - |
| Toggle1 | ToggleButton | - |
| Toggle2 | ToggleButton | - |
| Toggle3 | ToggleButton | - |
| Panelist 1 Score Percentage | TextBox | =IIf([Possible Score]=0,0,[Panelist 1 Score]/[Possible Score]) |
| Panelist 1 Score Label | Label | - |
| Panelist 2 Score Percentage | TextBox | =IIf([Possible Score]=0,0,[Panelist 2 Score]/[Possible Score]) |
| Panelist 2 Score Label | Label | - |
| Panelist 3 Score Percentage | TextBox | =IIf([Possible Score]=0,0,[Panelist 3 Score]/[Possible Score]) |
| Panelist 3 Score Label | Label | - |
| Possible Score | TextBox | Possible Score |
| Possible Score Label | Label | - |
| Adjusted Average Score | TextBox | Adjusted Average Score |
| Adjusted Average Score Label | Label | - |
| Adjusted Total Score Percentage | TextBox | =IIf([Possible Score]=0,0,[Adjusted Average Score]/[Possible Score]) |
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
| SubFrm Purple Panel Strengths Summary | Subform | - |
| SubFrm Purple Panel Developmental Areas Summary | Subform | - |
| Label63 | Label | - |
| Option67 | OptionButton | - |
| Label68 | Label | - |
| Option69 | OptionButton | - |
| Label70 | Label | - |
| CloseForm | CommandButton | - |
| SubmitFinalPanel | CommandButton | - |

## Subforms

- SubFrm
- SubFrm
- SubFrm
- SubFrm
- SubFrm

## Event Procedures

- AdjustScore_Click
- CloseFOrm_Click
- Form_Close
- Form_Open
- SelectPanelist_AfterUpdate
- SubmitFinalPanel_Click
