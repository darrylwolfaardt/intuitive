# Module: Form_Action List

**Type:** Form  
**Lines of Code:** 198  
**Source:** `ms_access_files\purple_weave\Forms\Frm Action List.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase

**Tables Accessed:**
- Qry
- ActionPriorityLookup
- Purple
- DepartmentLookup

**Forms Referenced:**
- Frm

## Procedures

### UpdateList

**Type:** Public Sub  
**Lines:** 64  

**Calls:** Chr, UpdateList, OpenRecordset

**Complexity Notes:**
- ⚠️ High branching (12 If statements)

### ActionList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** ActionList_DblClick

### ActionList_KeyDown

**Type:** Private Sub  
**Lines:** 16  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** ActionList_KeyDown

### ActionStatus_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** ActionStatus_AfterUpdate

### AddGeneralAction_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** AddGeneralAction_Click

### ClearFilters_Click

**Type:** Private Sub  
**Lines:** 16  

**Calls:** ClearFilters_Click

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CloseFOrm_Click

### CriteriaCombo1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CriteriaCombo1_AfterUpdate

### Dashboards_AfterUpdate

**Type:** Private Sub  
**Lines:** 15  

**Calls:** Dashboards_AfterUpdate, IsLoaded

### Filter1_AfterUpdate

**Type:** Private Sub  
**Lines:** 24  

**Calls:** Filter1_AfterUpdate

### Form_Activate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** Form_Activate

### Form_Open

**Type:** Private Sub  
**Lines:** 6  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### PrincipalProjectList_AfterUpdate

**Type:** Private Sub  
**Lines:** 9  

**Calls:** Column, PrincipalProjectList_AfterUpdate

### PrincipalProjectStatus_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** PrincipalProjectStatus_AfterUpdate

### StrCriteria1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** StrCriteria1_AfterUpdate

