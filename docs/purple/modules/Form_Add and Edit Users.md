# Module: Form_Add and Edit Users

**Type:** Form  
**Lines of Code:** 85  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Users.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- that
- End

**Forms Referenced:**
- Frm

## Procedures

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### Form_BeforeUpdate

**Type:** Private Sub  
**Lines:** 4  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_BeforeUpdate

### Form_Close

**Type:** Private Sub  
**Lines:** 6  

**Calls:** IsLoaded, Form_Close

### LEVEL_AfterUpdate

**Type:** Private Sub  
**Lines:** 52  

**Calls:** OpenRecordset, LEVEL_AfterUpdate, Fields

**Complexity Notes:**
- ⚠️ High branching (7 If statements)

