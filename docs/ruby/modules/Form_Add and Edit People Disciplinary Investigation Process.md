# Module: Form_Add and Edit People Disciplinary Investigation Process

**Type:** Form  
**Lines of Code:** 120  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit People Disciplinary Investigation Process.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase
- TempRecSet

**Tables Accessed:**
- People
- RecSet
- End
- TempRecSet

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

### SaveAndExit_Click

**Type:** Private Sub  
**Lines:** 94  

**Calls:** Fields, SaveAndExit_Click, OpenRecordset

**Complexity Notes:**
- ⚠️ High branching (6 If statements)

