# Module: Form_Add People Badges

**Type:** Form  
**Lines of Code:** 66  
**Source:** `ms_access_files\ruby\Forms\Frm Add People Badges.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- People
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

### SaveAndExit_Click

**Type:** Private Sub  
**Lines:** 40  

**Calls:** Fields, SaveAndExit_Click, IsLoaded, OpenRecordset

