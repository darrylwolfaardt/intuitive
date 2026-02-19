# Form: Edit Three Plus One Review

**Caption:** Edit Three Plus One Responses  
**Record Source:** People Three Plus One  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Edit Three Plus One Review.txt`

## Controls (39)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Calibri | Label | - |
| Calibri | CommandButton | - |
| Calibri | TextBox | - |
| Label10 | Label | - |
| Applicant | TextBox | =[Forms]![Frm Add and Edit Employee]![First Name] & \ |
| Reviewed By | TextBox | Reviewed By |
| Reviewed By Label | Label | - |
| Date of Review | TextBox | Date of Review |
| Date of Review Label | Label | - |
| Measurement Period From | TextBox | Measurement Period From |
| Measurement Period From Label | Label | - |
| Measurement Period To | TextBox | Measurement Period To |
| Measurement Period To Label | Label | - |
| People Three Plus One ID | TextBox | People Three Plus One ID |
| People ID | TextBox | =[Forms]![Frm Add and Edit Employee]![People ID] |
| Evidence to Adjust Score | TextBox | Evidence to Adjust Score |
| Evidence to Adjust Score Label | Label | - |
| Total Avg Score | TextBox | =[Total Avg Score Percentage]/20 |
| Total Avg Score Label | Label | - |
| Total Avg Score Percentage | TextBox | =[Forms]![Frm Edit Three Plus One Review]![SubFrm People Three Plus One ISP Cont |
| Total Avg Score Percentage Label | Label | - |
| Adjust Percentage | TextBox | Adjust Percentage |
| Adjust Percentage Label | Label | - |
| Final Score Percentage | TextBox | =[Total Avg Score Percentage]+[Adjust Percentage] |
| Final Score Percentage Label | Label | - |
| Final Score | TextBox | =[Final Score Percentage]/100*5 |
| Final Score Label | Label | - |
| SubFrm People Three Plus One ISP Contract | Subform | - |
| SubFrm People Three Plus One KPI Measurement Criteria | Subform | - |
| How Can Manager Serve Better | TextBox | How Can Manager Serve Better |
| How Can Manager Serve Better Label | Label | - |
| SubFrm People Three Plus One Feedback | Subform | - |
| High Leverage Development Target | TextBox | High Leverage Development Target |
| High Leverage Development Target Label | Label | - |
| Three Plus One Notes | TextBox | Three Plus One Notes |
| Three Plus One Notes Label | Label | - |
| CloseForm | CommandButton | - |
| PrintInterview | CommandButton | - |
| Email Indidvidual ISP Report | CommandButton | - |

## Subforms

- SubFrm
- SubFrm
- SubFrm

## Event Procedures

- CloseForm_Click
- Form_Close
- Form_Load
- PrintInterview_Click
