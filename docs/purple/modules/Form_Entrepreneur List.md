# Module: Form_Entrepreneur List

**Type:** Form  
**Lines of Code:** 478  
**Source:** `ms_access_files\purple\Forms\Frm Entrepreneur List.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase

**Tables Accessed:**
- DatabaseUsers
- Principal
- Delivery
- Divisions
- Qry
- IndustryLookup
- Lead

**Forms Referenced:**
- Frm

## Procedures

### UpdateList

**Type:** Public Sub  
**Lines:** 132  

**Calls:** OpenRecordset, UpdateList, Chr, Column

**Complexity Notes:**
- ⚠️ High branching (35 If statements)
- ⚠️ Large procedure (132 lines)

### AddEntrepreneur_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** AddEntrepreneur_Click

### ChangePassword_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** ChangePassword_Click

### ClearFilters_Click

**Type:** Private Sub  
**Lines:** 24  

**Calls:** Selected, ClearFilters_Click

### CriteriaCombo1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CriteriaCombo1_AfterUpdate

### CriteriaCombo2_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CriteriaCombo2_AfterUpdate

### Dashboards_AfterUpdate

**Type:** Private Sub  
**Lines:** 59  

**Calls:** IsLoaded, Dashboards_AfterUpdate

**Complexity Notes:**
- ⚠️ High branching (18 If statements)

### DuplicateFunction_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** DuplicateFunction_Click

### EntrepreneurList_DblClick

**Type:** Private Sub  
**Lines:** 7  
**Parameters:** `Cancel As Integer`  

**Calls:** EntrepreneurList_DblClick

### EntrepreneurList_KeyDown

**Type:** Private Sub  
**Lines:** 19  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** EntrepreneurList_KeyDown, DeleteEntrepreneur

**Complexity Notes:**
- ⚠️ High branching (6 If statements)

### EntrepreneurStatus_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** EntrepreneurStatus_AfterUpdate

### Filter1_AfterUpdate

**Type:** Private Sub  
**Lines:** 47  

**Calls:** Filter1_AfterUpdate, WHERE

**Complexity Notes:**
- ⚠️ High branching (11 If statements)

### Filter2_AfterUpdate

**Type:** Private Sub  
**Lines:** 47  

**Calls:** WHERE, Filter2_AfterUpdate

**Complexity Notes:**
- ⚠️ High branching (11 If statements)

### Form_Activate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** Form_Activate

### Form_Open

**Type:** Private Sub  
**Lines:** 58  
**Parameters:** `Cancel As Integer`  

**Calls:** OpenRecordset, Form_Open

**Complexity Notes:**
- ⚠️ High branching (7 If statements)

### ImportFunction_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** ImportFunction_Click

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### MaintenanceFunction_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** MaintenanceFunction_Click

### OpenSecondEP_Click

**Type:** Private Sub  
**Lines:** 5  

**Calls:** IsLoaded, OpenSecondEP_Click

### ReportMenu_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** ReportMenu_Click

### StrCriteria1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** StrCriteria1_AfterUpdate

### StrCriteria2_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** StrCriteria2_AfterUpdate

