# Module: Form_Add and Edit Position

**Type:** Form  
**Lines of Code:** 191  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit Position.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase

**Tables Accessed:**
- Terminated
- Applications

**Forms Referenced:**
- Frm

## Procedures

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 101  

**Calls:** CloseForm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (20 If statements)
- ⚠️ Large procedure (101 lines)

### Form_BeforeUpdate

**Type:** Private Sub  
**Lines:** 4  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_BeforeUpdate

### Form_Close

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Form_Close, IsLoaded

### Form_Open

**Type:** Private Sub  
**Lines:** 27  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### Position_Status_ID_AfterUpdate

**Type:** Private Sub  
**Lines:** 44  

**Calls:** Position_Status_ID_AfterUpdate, SendKeys, OpenRecordset

**Complexity Notes:**
- ⚠️ Uses SendKeys

