# Form: Edit Purple Panelists Rubric Metric Scores

**Caption:** Frm Edit Purple Panelists Rubric Metric Scores  
**Record Source:** Qry Edit Purple Panelists Main Form  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\gia\Forms\Frm Edit Purple Panelists Rubric Metric Scores.txt`

## Controls (35)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Calibri | Label | - |
| Calibri | CommandButton | - |
| Calibri | TextBox | - |
| Calibri | ListBox | - |
| Calibri | ComboBox | - |
| Label10 | Label | - |
| Purple Panelist | TextBox | Purple Panelist |
| Purple Panelist Total Score | TextBox | Purple Panelist Total Score |
| Purple Panelist Total Score Label | Label | - |
| Purple Panelist ID | TextBox | Purple Panelist ID |
| Submitted | CheckBox | Submitted |
| SubmittedLabel | Label | - |
| Label61 | Label | - |
| Possible Total Score | TextBox | Possible Total Score |
| Possible Total Score Label | Label | - |
| PercentageScore | TextBox | =IIf([Possible Total Score]=0,0,Round(([Purple Panelist Total Score]/[Possible T |
| Label74 | Label | - |
| Purple Panel Status ID | TextBox | Purple Panel Status ID |
| Business Area | TextBox | Business Area |
| Rubric ID | ComboBox | Rubric ID |
| Rubric ID Label | Label | - |
| ChangeRubric | CommandButton | - |
| Changed Rubric Switch | CheckBox | Changed Rubric Switch |
| SubFrm Purple Panelist Metric Scores | Subform | - |
| SubFrm Metric Description | Subform | - |
| SubFrm Purple Panelist Score Evidence | Subform | - |
| Metric | TextBox | - |
| Score Description | TextBox | - |
| SubFrm Purple Panelist Strengths | Subform | - |
| SubFrm Purple Panelist Developmental Areas | Subform | - |
| Questions | TextBox | Questions |
| Questions Label | Label | - |
| CloseForm | CommandButton | - |
| Submitpanel | CommandButton | - |
| DisplayConfidentialityStatement | CommandButton | - |

## Subforms

- SubFrm
- SubFrm
- SubFrm
- SubFrm
- SubFrm

## Event Procedures

- ChangeRubric_Click
- CloseFOrm_Click
- DisplayConfidentialityStatement_Click
- Form_Close
- Form_Open
- Form_Timer
- Submitpanel_Click
