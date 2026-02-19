# Module: Form_Lead Report Date Dialog

**Type:** Form  
**Lines of Code:** 141  
**Source:** `ms_access_files\purple\Forms\Frm Lead Report Date Dialog.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- Temp
- If

**Forms Referenced:**
- Frm

## Procedures

### OKButton_Click

**Type:** Private Sub  
**Lines:** 90  

**Calls:** OKButton_Click, OpenRecordset, Fields, Column

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (9 If statements)

### CancelButton_Click

**Type:** Private Sub  
**Lines:** 16  

**Calls:** IsLoaded, CancelButton_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### ReportType_AfterUpdate

**Type:** Private Sub  
**Lines:** 27  

**Calls:** ReportType_AfterUpdate

