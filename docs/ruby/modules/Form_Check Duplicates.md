# Module: Form_Check Duplicates

**Type:** Form  
**Lines of Code:** 96  
**Source:** `ms_access_files\ruby\Forms\Frm Check Duplicates.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase

**Tables Accessed:**
- People
- Applications
- Qry

## Procedures

### UpdateList

**Type:** Public Sub  
**Lines:** 20  

**Calls:** Chr, UpdateList

### UpdateNumber

**Type:** Public Sub  
**Lines:** 20  

**Calls:** UpdateNumber, OpenRecordset

### ApplicantList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** ApplicantList_DblClick

### ApplicantList_KeyDown

**Type:** Private Sub  
**Lines:** 18  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** ApplicantList_KeyDown

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseForm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### Form_Open

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### StrCriteria1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** StrCriteria1_AfterUpdate

