# Module: Form_Job Code List

**Type:** Form  
**Lines of Code:** 264  
**Source:** `ms_access_files\ruby\Forms\Frm Job Code List.txt`

## Dependencies

**Module Dependencies:**
- QesRecSet
- ModRecSet
- RecSet
- Actdatabase
- DocRecSet

**Tables Accessed:**
- Telephone
- Job
- Training
- RecSet
- Qry
- Pre

**Forms Referenced:**
- Frm

## Procedures

### UpdateList

**Type:** Public Sub  
**Lines:** 25  

**Calls:** Chr, UpdateList

### AddJob_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** AddJob_Click

### ClearFilters_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** ClearFilters_Click

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseForm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### EditApplicationSteps_Click

**Type:** Private Sub  
**Lines:** 11  

**Calls:** EditApplicationSteps_Click

### EditRegretReasons_Click

**Type:** Private Sub  
**Lines:** 11  

**Calls:** EditRegretReasons_Click

### Form_Open

**Type:** Private Sub  
**Lines:** 3  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### JobCodeList_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** JobCodeList_AfterUpdate

### JobCodeList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** JobCodeList_DblClick

### OpenJobProfile_Click

**Type:** Private Sub  
**Lines:** 30  

**Calls:** OpenJobProfile_Click, Column

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### StrCriteria1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** StrCriteria1_AfterUpdate

### ViewPreAppointmentDocuments_Click

**Type:** Private Sub  
**Lines:** 43  

**Calls:** Fields, ViewPreAppointmentDocuments_Click, OpenRecordset

### ViewTelephoneInterviewQuestions_Click

**Type:** Private Sub  
**Lines:** 42  

**Calls:** Fields, OpenRecordset, ViewTelephoneInterviewQuestions_Click

### ViewTrainingModules_Click

**Type:** Private Sub  
**Lines:** 45  

**Calls:** Fields, ViewTrainingModules_Click, OpenRecordset

