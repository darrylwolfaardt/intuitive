# Module: Form_Add and Edit Training Modules

**Type:** Form  
**Lines of Code:** 174  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit Training Modules.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- Training
- End
- RecSet

**Forms Referenced:**
- Frm

## Procedures

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseForm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### Form_Close

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Form_Close, IsLoaded

### SaveAndAdd_Click

**Type:** Private Sub  
**Lines:** 57  

**Calls:** Fields, IsLoaded, SaveAndAdd_Click, OpenRecordset

### SaveAndExit_Click

**Type:** Private Sub  
**Lines:** 90  

**Calls:** Fields, SaveAndExit_Click, OpenRecordset

