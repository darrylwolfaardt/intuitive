# Module: Form_Entrepreneur Company Principal Project List

**Type:** Form  
**Lines of Code:** 176  
**Source:** `ms_access_files\audit\Forms\Frm Entrepreneur Company Principal Project List.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase

**Tables Accessed:**
- Entrepreneur
- VA
- Qry

**Forms Referenced:**
- Frm

## Procedures

### UpdateList

**Type:** Private Sub  
**Lines:** 60  

**Calls:** Column, UpdateList, Chr, OpenRecordset

**Complexity Notes:**
- ⚠️ High branching (9 If statements)

### InitialiseNewAudit

**Type:** Private Sub  
**Lines:** 17  

**Calls:** InitialiseNewAudit

### AddNewAudit_Click

**Type:** Private Sub  
**Lines:** 23  

**Calls:** AddNewAudit_Click, OpenRecordset

### ClearFilters_Click

**Type:** Private Sub  
**Lines:** 11  

**Calls:** ClearFilters_Click

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CloseForm_Click

### CompanyPrincipalProjectList_DblClick

**Type:** Private Sub  
**Lines:** 20  
**Parameters:** `Cancel As Integer`  

**Calls:** CompanyPrincipalProjectList_DblClick, OpenRecordset

### Filter1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** Filter1_AfterUpdate

### Form_Open

**Type:** Private Sub  
**Lines:** 12  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### MaintenanceMenu_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** MaintenanceMenu_Click

### StrCriteria1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** StrCriteria1_AfterUpdate

### VAPackAuditStatus_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** VAPackAuditStatus_AfterUpdate

