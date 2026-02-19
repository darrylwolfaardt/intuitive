# Module: Form_Add and Edit Purple Panels

**Type:** Form  
**Lines of Code:** 95  
**Source:** `ms_access_files\gia\Forms\Frm Add and Edit Purple Panels.txt`

## Dependencies

**Module Dependencies:**
- ActDatabase

**Tables Accessed:**
- Qry
- Purple

**Forms Referenced:**
- Frm

## Procedures

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 41  

**Calls:** OpenRecordset, CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### Form_Close

**Type:** Private Sub  
**Lines:** 12  

**Calls:** Column, Form_Close, IsLoaded

### Form_Open

**Type:** Private Sub  
**Lines:** 33  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

