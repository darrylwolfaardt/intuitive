# Module: Form_Add and Edit People Qualifications and Certifications

**Type:** Form  
**Lines of Code:** 66  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit People Qualifications and Certifications.txt`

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

### SaveAndExit_Click

**Type:** Private Sub  
**Lines:** 40  

**Calls:** Fields, SaveAndExit_Click, OpenRecordset

