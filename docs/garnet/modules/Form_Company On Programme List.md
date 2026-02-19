# Module: Form_Company On Programme List

**Type:** Form  
**Lines of Code:** 218  
**Source:** `ms_access_files\garnet\Forms\Frm Company On Programme List.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase

**Tables Accessed:**
- Delivery
- IndustryLookup
- Principal
- Qry

**Forms Referenced:**
- Frm

## Procedures

### UpdateList

**Type:** Public Sub  
**Lines:** 61  

**Calls:** WHERE, OpenRecordset, Chr, UpdateList

**Complexity Notes:**
- ⚠️ High branching (10 If statements)

### ClearFilters_Click

**Type:** Private Sub  
**Lines:** 16  

**Calls:** ClearFilters_Click

### CompanyList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** CompanyList_DblClick

### CompanyList_KeyDown

**Type:** Private Sub  
**Lines:** 9  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** CompanyList_KeyDown

### CriteriaCombo1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CriteriaCombo1_AfterUpdate

### Dashboards_AfterUpdate

**Type:** Private Sub  
**Lines:** 41  

**Calls:** Dashboards_AfterUpdate, IsLoaded

**Complexity Notes:**
- ⚠️ High branching (12 If statements)

### EntrepreneurStatus_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** EntrepreneurStatus_AfterUpdate

### Filter1_AfterUpdate

**Type:** Private Sub  
**Lines:** 22  

**Calls:** Filter1_AfterUpdate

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

