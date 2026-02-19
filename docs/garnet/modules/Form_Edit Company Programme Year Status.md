# Module: Form_Edit Company Programme Year Status

**Type:** Form  
**Lines of Code:** 167  
**Source:** `ms_access_files\garnet\Forms\Frm Edit Company Programme Year Status.txt`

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

### Break_Start_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Break_Start_AfterUpdate, DateAdd

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 52  

**Calls:** Fields, OpenRecordset, CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### Company_Programme_Year_Status_ID_AfterUpdate

**Type:** Private Sub  
**Lines:** 58  

**Calls:** DateAdd, OpenRecordset, Company_Programme_Year_Status_ID_AfterUpdate

**Complexity Notes:**
- ⚠️ High branching (8 If statements)

### Form_Close

**Type:** Private Sub  
**Lines:** 5  

**Calls:** IsLoaded, Form_Close

### Form_Open

**Type:** Private Sub  
**Lines:** 33  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open, DateAdd

