# Form: ZZZ Save Frm Edit Purple Panelists Rubric Metric Scores

**Caption:** Frm Edit Purple Panelists Rubric Metric Scores  
**Record Source:** Qry Edit Purple Panelists Main Form  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\gia\Forms\ZZZ Save Frm Edit Purple Panelists Rubric Metric Scores.txt`

## Controls (41)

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
| Questions | TextBox | Questions |
| Questions Label | Label | - |
| Submitted | CheckBox | Submitted |
| SubmittedLabel | Label | - |
| Label61 | Label | - |
| Possible Total Score | TextBox | Possible Total Score |
| Possible Total Score Label | Label | - |
| Text73 | TextBox | =IIf([Possible Total Score]=0,0,[Purple Panelist Total Score]/[Possible Total Sc |
| Label74 | Label | - |
| Purple Panel Status ID | TextBox | Purple Panel Status ID |
| Business Area | TextBox | Business Area |
| SubFrm Purple Panelist Strengths | Subform | - |
| SubFrm Purple Panelist Developmental Areas | Subform | - |
| Rubric ID | ComboBox | Rubric ID |
| Rubric ID Label | Label | - |
| ChangeRubric | CommandButton | - |
| Changed Rubric Switch | CheckBox | Changed Rubric Switch |
| Metric Description | TextBox | Metric Description |
| Purple Panelist Score Evidence 1 | TextBox | Purple Panelist Score Evidence 1 |
| Purple Panelist Score Evidence 1 Label | Label | - |
| Purple Panelist Score Evidence 2 | TextBox | Purple Panelist Score Evidence 2 |
| Purple Panelist Score Evidence 2 Label | Label | - |
| Purple Panelist Score Evidence 3 | TextBox | Purple Panelist Score Evidence 3 |
| Purple Panelist Score Evidence 3 Label | Label | - |
| Label41 | Label | - |
| SubFrm Purple Panelist Metric Scores | Subform | - |
| SubFrm Purple Panelist Metric Scores Label | Label | - |
| CloseForm | CommandButton | - |
| Submitpanel | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Edit Purple Panelists Rubric Metric Scores]) |
| Label24 | Label | - |

## Subforms

- SubFrm
- SubFrm
- SubFrm

## Event Procedures

- ChangeRubric_Click
- CloseFOrm_Click
- Form_Close
- Form_Open
- Form_Timer
- Submitpanel_Click
