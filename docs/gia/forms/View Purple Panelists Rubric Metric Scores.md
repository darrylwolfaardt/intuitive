# Form: View Purple Panelists Rubric Metric Scores

**Caption:** Frm View Rubric Metric Scores  
**Record Source:** Qry View Purple Panelists Rubric Metric Scores  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\gia\Forms\Frm View Purple Panelists Rubric Metric Scores.txt`

## Controls (16)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Calibri | Label | - |
| Calibri | CommandButton | - |
| Calibri | TextBox | - |
| Calibri | ListBox | - |
| Calibri | ComboBox | - |
| Purple Panelist | TextBox | Purple Panelist |
| Purple Panelist ID | TextBox | Purple Panelist ID |
| Business Area | TextBox | Business Area |
| SubFrm Purple Panelist Strengths | Subform | - |
| SubFrm Purple Panelist Developmental Areas | Subform | - |
| Metric Description | TextBox | Metric Description |
| Metric | ListBox | - |
| SubFrm View Purple Panelist Score Evidence | Subform | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm View Purple Panelists Rubric Metric Scores]) |
| Label24 | Label | - |

## Subforms

- SubFrm
- SubFrm
- SubFrm

## Event Procedures

- CloseFOrm_Click
- Form_Open
- Metric_AfterUpdate
