# Module: Form_Edit Company Status

**Type:** Form  
**Lines of Code:** 130  
**Source:** `ms_access_files\garnet\Forms\Frm Edit Company Status.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- RecSet

**Tables Accessed:**
- Entrepreneur
- RecSet

**Forms Referenced:**
- Frm

## Procedures

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 45  

**Calls:** Fields, OpenRecordset, CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### Company_Status_ID_AfterUpdate

**Type:** Private Sub  
**Lines:** 55  

**Calls:** Fields, Company_Status_ID_AfterUpdate, to, OpenRecordset

**Complexity Notes:**
- ⚠️ Uses SendKeys

### Form_Open

**Type:** Private Sub  
**Lines:** 14  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### Override_Status_Rules_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** Override_Status_Rules_AfterUpdate

