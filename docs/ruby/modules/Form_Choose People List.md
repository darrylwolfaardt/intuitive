# Module: Form_Choose People List

**Type:** Form  
**Lines of Code:** 118  
**Source:** `ms_access_files\ruby\Forms\Frm Choose People List.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase

**Tables Accessed:**
- Applications
- Qry

**Forms Referenced:**
- Frm

## Procedures

### UpdateList

**Type:** Public Sub  
**Lines:** 31  

**Calls:** Chr, UpdateList

### AddPerson_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** AddPerson_Click

### AddSelectedPerson_Click

**Type:** Private Sub  
**Lines:** 23  

**Calls:** AddSelectedPerson_Click, OpenRecordset, WHERE

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseForm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### FilterBy_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** FilterBy_AfterUpdate

### Form_Open

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### JobList_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** JobList_AfterUpdate

### PeopleList_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** PeopleList_AfterUpdate

### PeopleList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** PeopleList_DblClick

### StrCriteria1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** StrCriteria1_AfterUpdate

