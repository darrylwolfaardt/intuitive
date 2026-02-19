# Module: Form_Add and Edit People Training Modules and Sessions

**Type:** Form  
**Lines of Code:** 229  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit People Training Modules and Sessions.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- People
- RecSet
- End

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

### Job_Code_Training_Module_ID_AfterUpdate

**Type:** Private Sub  
**Lines:** 14  

**Calls:** Job_Code_Training_Module_ID_AfterUpdate, Column

### Job_Code_Training_Session_ID_AfterUpdate

**Type:** Private Sub  
**Lines:** 9  

**Calls:** Job_Code_Training_Session_ID_AfterUpdate, Column

### SaveAndAdd_Click

**Type:** Private Sub  
**Lines:** 71  

**Calls:** Fields, IsLoaded, SaveAndAdd_Click, OpenRecordset

### SaveAndExit_Click

**Type:** Private Sub  
**Lines:** 88  

**Calls:** Fields, SaveAndExit_Click, OpenRecordset

**Complexity Notes:**
- ⚠️ High branching (7 If statements)

### TrainingType_AfterUpdate

**Type:** Private Sub  
**Lines:** 17  

**Calls:** TrainingType_AfterUpdate

