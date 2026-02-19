# Module: Form_Recruitment List

**Type:** Form  
**Lines of Code:** 389  
**Source:** `ms_access_files\ruby\Forms\Frm Recruitment List.txt`

## Dependencies

**Module Dependencies:**
- JobRecSet
- Actdatabase
- AppRecSet

**Tables Accessed:**
- End
- Application
- Job
- Positions
- Applications
- Qry
- Companies
- PayPointLkup
- JobRecSet

**Forms Referenced:**
- Frm

## Procedures

### UpdateList

**Type:** Public Sub  
**Lines:** 53  

**Calls:** Chr, UpdateList

**Complexity Notes:**
- ⚠️ High branching (10 If statements)

### AddApplicant_Click

**Type:** Private Sub  
**Lines:** 7  

**Calls:** AddApplicant_Click

### AddPosition_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** AddPosition_Click

### ApplicationList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** ApplicationList_DblClick

### ApplicationList_KeyDown

**Type:** Private Sub  
**Lines:** 19  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** ApplicationList_KeyDown

### ApplicationSortBy_AfterUpdate

**Type:** Private Sub  
**Lines:** 33  

**Calls:** ApplicationSortBy_AfterUpdate

**Complexity Notes:**
- ⚠️ High branching (15 If statements)

### ApplicationSortIn_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** ApplicationSortIn_AfterUpdate

### ClearFilters_Click

**Type:** Private Sub  
**Lines:** 18  

**Calls:** ClearFilters_Click

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CloseForm_Click

### CopyApplications_Click

**Type:** Private Sub  
**Lines:** 9  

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

### OpenJobProfile_Click

**Type:** Private Sub  
**Lines:** 26  

**Calls:** OpenJobProfile_Click, Column

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### PeopleInformation_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** PeopleInformation_Click

### PositionList_AfterUpdate

**Type:** Private Sub  
**Lines:** 9  

**Calls:** PositionList_AfterUpdate, Column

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

### TelephoneInterview_Click

**Type:** Private Sub  
**Lines:** 44  

**Calls:** Fields, TelephoneInterview_Click, OpenRecordset

