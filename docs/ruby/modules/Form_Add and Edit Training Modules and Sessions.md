# Module: Form_Add and Edit Training Modules and Sessions

**Type:** Form  
**Lines of Code:** 310  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit Training Modules and Sessions.txt`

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
**Lines:** 97  

**Calls:** Fields, IsLoaded, SaveAndAdd_Click, OpenRecordset

### SaveAndExit_Click

**Type:** Private Sub  
**Lines:** 152  

**Calls:** Fields, SaveAndExit_Click, OpenRecordset

**Complexity Notes:**
- ⚠️ High branching (7 If statements)
- ⚠️ Large procedure (152 lines)

### TrainingType_AfterUpdate

**Type:** Private Sub  
**Lines:** 33  

**Calls:** TrainingType_AfterUpdate

