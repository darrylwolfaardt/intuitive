# Module: Form_Company List

**Type:** Form  
**Lines of Code:** 236  
**Source:** `ms_access_files\garnet\Forms\Frm Company List.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase

**Tables Accessed:**
- Delivery
- Principal
- Qry

**Forms Referenced:**
- Frm

## Procedures

### UpdateList

**Type:** Public Sub  
**Lines:** 74  

**Calls:** OpenRecordset, Column, Chr, UpdateList

**Complexity Notes:**
- ⚠️ High branching (10 If statements)

### ClearFilters_Click

**Type:** Private Sub  
**Lines:** 20  

**Calls:** Selected, ClearFilters_Click

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CloseFOrm_Click

### CompanyList_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CompanyList_AfterUpdate

### CompanyList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** CompanyList_DblClick

### CompanyStatus_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CompanyStatus_AfterUpdate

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

### Filter1_AfterUpdate

**Type:** Private Sub  
**Lines:** 20  

**Calls:** Filter1_AfterUpdate

### Form_Activate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** Form_Activate

### Form_Open

**Type:** Private Sub  
**Lines:** 20  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### MaintenanceFunction_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** MaintenanceFunction_Click

### MonthlyBillingsFunction_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** MonthlyBillingsFunction_Click

### PrincipalProjectList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** PrincipalProjectList_DblClick

### ReportMenu_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** ReportMenu_Click

### StrCriteria1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** StrCriteria1_AfterUpdate

