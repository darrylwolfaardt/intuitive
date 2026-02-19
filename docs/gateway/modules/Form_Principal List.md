# Module: Form_Principal List

**Type:** Form  
**Lines of Code:** 129  
**Source:** `ms_access_files\gateway\Forms\Frm Principal List.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase

**Tables Accessed:**
- Principal
- Qry

**Forms Referenced:**
- Frm

## Procedures

### UpdateList

**Type:** Public Sub  
**Lines:** 24  

**Calls:** Chr, UpdateList

### AddProject_Click

**Type:** Private Sub  
**Lines:** 5  

**Calls:** AddProject_Click

### Form_Open

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### PrincipalList_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** PrincipalList_AfterUpdate

### PrincipalList_DblClick

**Type:** Private Sub  
**Lines:** 7  
**Parameters:** `Cancel As Integer`  

**Calls:** PrincipalList_DblClick

### PrincipalList_KeyDown

**Type:** Private Sub  
**Lines:** 13  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** PrincipalList_KeyDown

### PrincipalProjectList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** PrincipalProjectList_DblClick

### PrincipalProjectList_KeyDown

**Type:** Private Sub  
**Lines:** 32  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** PrincipalProjectList_KeyDown, WHERE, OpenRecordset

**Complexity Notes:**
- ⚠️ High branching (6 If statements)

### StrCriteria1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** StrCriteria1_AfterUpdate

