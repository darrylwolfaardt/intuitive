# Module: Form_People Vault List

**Type:** Form  
**Lines of Code:** 242  
**Source:** `ms_access_files\ruby\Forms\Frm People Vault List.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase

**Tables Accessed:**
- Job
- Positions
- Applications
- Qry
- Companies
- PayPointLkup

**Forms Referenced:**
- Frm

## Procedures

### UpdateList

**Type:** Public Sub  
**Lines:** 46  

**Calls:** Chr, UpdateList

**Complexity Notes:**
- ⚠️ High branching (10 If statements)

### ClearFilters_Click

**Type:** Private Sub  
**Lines:** 17  

**Calls:** ClearFilters_Click

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CloseForm_Click

### CopyApplications_Click

**Type:** Private Sub  
**Lines:** 11  

**Calls:** CopyApplications_Click

### CriteriaCombo1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CriteriaCombo1_AfterUpdate

### Dashboards_AfterUpdate

**Type:** Private Sub  
**Lines:** 21  

**Calls:** Dashboards_AfterUpdate, IsLoaded

**Complexity Notes:**
- ⚠️ High branching (6 If statements)

### DuplicateFunction_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** DuplicateFunction_Click

### EditPosiiton_Click

**Type:** Private Sub  
**Lines:** 8  

**Calls:** EditPosiiton_Click, Column

### Filter1_AfterUpdate

**Type:** Private Sub  
**Lines:** 23  

**Calls:** Filter1_AfterUpdate

### Form_Activate

**Type:** Private Sub  
**Lines:** 4  

**Calls:** Form_Activate

### Form_Open

**Type:** Private Sub  
**Lines:** 6  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### MaintenanceFunction_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** MaintenanceFunction_Click

### PeopleInformation_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** PeopleInformation_Click

### PositionList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** PositionList_DblClick

### PositionList_KeyDown

**Type:** Private Sub  
**Lines:** 32  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** WHERE, OpenRecordset, PositionList_KeyDown

**Complexity Notes:**
- ⚠️ High branching (6 If statements)

### PositionStatus_AfterUpdate

**Type:** Private Sub  
**Lines:** 15  

**Calls:** PositionStatus_AfterUpdate

### ReportMenu_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** ReportMenu_Click

### StrCriteria1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** StrCriteria1_AfterUpdate

### ViewOtherApplicants_Click

**Type:** Private Sub  
**Lines:** 7  

**Calls:** ViewOtherApplicants_Click

