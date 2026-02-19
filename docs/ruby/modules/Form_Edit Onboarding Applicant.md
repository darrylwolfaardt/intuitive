# Module: Form_Edit Onboarding Applicant

**Type:** Form  
**Lines of Code:** 247  
**Source:** `ms_access_files\ruby\Forms\Frm Edit Onboarding Applicant.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- HisRecSet
- Actdatabase

**Tables Accessed:**
- End
- RecSet
- Forms
- Applications
- Qry
- HisRecSet
- Companies
- the

**Forms Referenced:**
- Frm

## Procedures

### SaveTheChanges

**Type:** Public Sub  
**Lines:** 122  

**Calls:** Fields, Str, To, OpenRecordset, SaveTheChanges

**Complexity Notes:**
- ⚠️ High branching (10 If statements)
- ⚠️ Large procedure (122 lines)

### Application_Notes_AfterUpdate

**Type:** Private Sub  
**Lines:** 4  

**Calls:** Application_Notes_AfterUpdate

### Application_Status_ID_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Application_Status_ID_AfterUpdate

### Application_Status_Notes_AfterUpdate

**Type:** Private Sub  
**Lines:** 7  

**Calls:** Application_Status_Notes_AfterUpdate

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 35  

**Calls:** CloseForm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### EditApplicant_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** EditApplicant_Click

### Form_Open

**Type:** Private Sub  
**Lines:** 24  
**Parameters:** `Cancel As Integer`  

**Calls:** Fields, OpenRecordset, Form_Open, Column

### SaveIt_Click

**Type:** Private Sub  
**Lines:** 18  

**Calls:** SaveIt_Click

### Start_Date_AfterUpdate

**Type:** Private Sub  
**Lines:** 4  

**Calls:** Start_Date_AfterUpdate

