# Module: Form_Configure Job Application Steps

**Type:** Form  
**Lines of Code:** 58  
**Source:** `ms_access_files\ruby\Forms\Frm Configure Job Application Steps.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- Job
- Next

**Forms Referenced:**
- Frm

## Procedures

### AddToList_Click

**Type:** Private Sub  
**Lines:** 21  

**Calls:** Fields, AddToList_Click, Column, OpenRecordset

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseForm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### Form_Close

**Type:** Private Sub  
**Lines:** 6  

**Calls:** Form_Close, IsLoaded

### InTheList_KeyDown

**Type:** Private Sub  
**Lines:** 9  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** InTheList_KeyDown

