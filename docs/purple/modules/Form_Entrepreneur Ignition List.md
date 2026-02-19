# Module: Form_Entrepreneur Ignition List

**Type:** Form  
**Lines of Code:** 273  
**Source:** `ms_access_files\purple\Forms\Frm Entrepreneur Ignition List.txt`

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
**Lines:** 67  

**Calls:** Chr, OpenRecordset, UpdateList, DateAdd, WHERE

**Complexity Notes:**
- ⚠️ High branching (11 If statements)

### ClearFilters_Click

**Type:** Private Sub  
**Lines:** 16  

**Calls:** ClearFilters_Click

### CriteriaCombo1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CriteriaCombo1_AfterUpdate

### Dashboards_AfterUpdate

**Type:** Private Sub  
**Lines:** 59  

**Calls:** IsLoaded, Dashboards_AfterUpdate

**Complexity Notes:**
- ⚠️ High branching (18 If statements)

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
**Lines:** 41  

**Calls:** Filter1_AfterUpdate, WHERE

**Complexity Notes:**
- ⚠️ High branching (9 If statements)

### Form_Activate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** Form_Activate

### Form_Open

**Type:** Private Sub  
**Lines:** 15  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### ReportMenu_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** ReportMenu_Click

### StrCriteria1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** StrCriteria1_AfterUpdate

