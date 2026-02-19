# Module: Form_Edit VA Pack Audit Status

**Type:** Form  
**Lines of Code:** 153  
**Source:** `ms_access_files\audit\Forms\Frm Edit VA Pack Audit Status.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- HisRecSet
- Actdatabase

**Tables Accessed:**
- RecSet
- Temp
- Entrepreneur
- End
- HisRecSet

**Forms Referenced:**
- Frm

## Procedures

### SaveTheChanges

**Type:** Public Sub  
**Lines:** 60  

**Calls:** Fields, SaveTheChanges, OpenRecordset

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 26  

**Calls:** CloseForm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### Form_Close

**Type:** Private Sub  
**Lines:** 5  

**Calls:** IsLoaded, Form_Close

### Form_Open

**Type:** Private Sub  
**Lines:** 24  
**Parameters:** `Cancel As Integer`  

**Calls:** Column, Form_Open

### New_Status_Note_AfterUpdate

**Type:** Private Sub  
**Lines:** 4  

**Calls:** New_Status_Note_AfterUpdate

### SaveIt_Click

**Type:** Private Sub  
**Lines:** 8  

**Calls:** SaveIt_Click

### SubFrm_VA_Pack_Audit_Score_Detail_Enter

**Type:** Private Sub  
**Lines:** 4  

**Calls:** SubFrm_VA_Pack_Audit_Score_Detail_Enter

### VA_Pack_Audit_Status_ID_AfterUpdate

**Type:** Private Sub  
**Lines:** 4  

**Calls:** VA_Pack_Audit_Status_ID_AfterUpdate

