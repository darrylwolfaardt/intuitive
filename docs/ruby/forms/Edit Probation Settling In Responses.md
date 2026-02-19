# Form: Edit Probation Settling In Responses

**Caption:** Add and Edit Probabtion Settling In Interview  
**Record Source:** People Probabtion Interviews  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Edit Probation Settling In Responses.txt`

## Controls (17)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Calibri | Label | - |
| Calibri | CommandButton | - |
| Calibri | TextBox | - |
| Label10 | Label | - |
| Applicant | TextBox | =[Forms]![Frm Add and Edit Employee]![First Name] & \ |
| Interviewed By | TextBox | Interviewed By |
| Interviewed By Label | Label | - |
| Date Interviewed | TextBox | Date Interviewed |
| Date Interviewed Label | Label | - |
| People ID | TextBox | People ID |
| SubFrm People Probabtion Interview Settling In Responses | Subform | - |
| Interviewer Comments | TextBox | Interviewer Comments |
| Interviewer Comments Label | Label | - |
| Actions to be Taken | TextBox | Actions to be Taken |
| Actions to be Taken Label | Label | - |
| CloseForm | CommandButton | - |
| PrintInterview | CommandButton | - |

## Subforms

- SubFrm

## Event Procedures

- CloseForm_Click
- Form_Close
