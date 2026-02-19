# Module: Form_Lump Sum Allocation Dialog

**Type:** Form  
**Lines of Code:** 79  
**Source:** `ms_access_files\garnet\Forms\Frm Lump Sum Allocation Dialog.txt`

## Dependencies

**Module Dependencies:**
- QryDef
- Actdatabase
- QryRecSet
- RecSet

**Tables Accessed:**
- QryRecSet
- Temp

**Forms Referenced:**
- Frm

## Procedures

### Form_Close

**Type:** Private Sub  
**Lines:** 7  

**Calls:** IsLoaded, Form_Close

### OKButton_Click

**Type:** Private Sub  
**Lines:** 51  

**Calls:** OKButton_Click, OpenRecordset, Fields, Eval, QueryDefs

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### CancelButton_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CancelButton_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

