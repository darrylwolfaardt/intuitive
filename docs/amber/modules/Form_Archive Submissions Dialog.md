# Module: Form_Archive Submissions Dialog

**Type:** Form  
**Lines of Code:** 215  
**Source:** `ms_access_files\amber\Forms\Frm Archive Submissions Dialog.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- ArcRecSet
- ArcRecSet2
- RecSet
- ArcRecSet3

**Tables Accessed:**
- Submissions
- RecSet
- Qry
- Entrepreneur

**Forms Referenced:**
- Frm

## Procedures

### Form_Open

**Type:** Private Sub  
**Lines:** 4  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### OKButton_Click

**Type:** Private Sub  
**Lines:** 190  

**Calls:** Fields, OKButton_Click, OpenRecordset, Column

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ Large procedure (190 lines)

### CancelButton_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CancelButton_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

