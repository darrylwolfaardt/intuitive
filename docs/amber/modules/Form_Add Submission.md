# Module: Form_Add Submission

**Type:** Form  
**Lines of Code:** 79  
**Source:** `ms_access_files\amber\Forms\Frm Add Submission.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- Submissions
- RecSet

**Forms Referenced:**
- Frm

## Procedures

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CloseForm_Click

### CloseFormAndSave_Click

**Type:** Private Sub  
**Lines:** 57  

**Calls:** WHERE, CloseFormAndSave_Click, OpenRecordset, Fields

### Form_Close

**Type:** Private Sub  
**Lines:** 5  

**Calls:** IsLoaded, Form_Close

### Form_Open

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** Year, Form_Open, Column

