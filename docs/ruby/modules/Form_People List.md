# Module: Form_People List

**Type:** Form  
**Lines of Code:** 156  
**Source:** `ms_access_files\ruby\Forms\Frm People List.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase

**Tables Accessed:**
- People
- Application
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
**Lines:** 3  

**Calls:** AddPerson_Click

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
**Lines:** 6  
**Parameters:** `Cancel As Integer`  

**Calls:** PeopleList_DblClick

### PeopleList_KeyDown

**Type:** Private Sub  
**Lines:** 37  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** PeopleList_KeyDown, OpenRecordset, WHERE

**Complexity Notes:**
- ⚠️ High branching (7 If statements)

### StrCriteria1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** StrCriteria1_AfterUpdate

### ViewTelephoneInterview_Click

**Type:** Private Sub  
**Lines:** 23  

**Calls:** ViewTelephoneInterview_Click, OpenRecordset

