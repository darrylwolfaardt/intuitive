# Module: Form_Proposal List

**Type:** Form  
**Lines of Code:** 227  
**Source:** `ms_access_files\emerald\Forms\Frm Proposal List.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase

**Tables Accessed:**
- DatabaseUsers
- Proposal
- Qry

**Forms Referenced:**
- Frm

## Procedures

### UpdateList

**Type:** Public Sub  
**Lines:** 66  

**Calls:** Chr, UpdateList, Column, OpenRecordset

**Complexity Notes:**
- ⚠️ High branching (9 If statements)

### AddProposal_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** AddProposal_Click

### ChangePassword_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** ChangePassword_Click

### ClearFilters_Click

**Type:** Private Sub  
**Lines:** 22  

**Calls:** ClearFilters_Click, Selected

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
**Lines:** 15  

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

### MaintenanceFunction_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** MaintenanceFunction_Click

### ProposalList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** ProposalList_DblClick

### ProposalList_KeyDown

**Type:** Private Sub  
**Lines:** 38  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** ProposalList_KeyDown

**Complexity Notes:**
- ⚠️ High branching (6 If statements)

### ProposalStatus_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** ProposalStatus_AfterUpdate

### ReportMenu_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** ReportMenu_Click

### StrCriteria1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** StrCriteria1_AfterUpdate

