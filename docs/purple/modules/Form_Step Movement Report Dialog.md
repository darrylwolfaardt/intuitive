# Module: Form_Step Movement Report Dialog

**Type:** Form  
**Lines of Code:** 147  
**Source:** `ms_access_files\purple\Forms\Frm Step Movement Report Dialog.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase
- QryDef
- TblRecSet

**Tables Accessed:**
- Temp
- Loop

**Forms Referenced:**
- Frm

## Procedures

### PopulateStepTable

**Type:** Public Sub  
**Lines:** 65  

**Calls:** OpenRecordset, Eval, Fields, PopulateStepTable, QueryDefs

**Complexity Notes:**
- ⚠️ High branching (6 If statements)

### Form_Close

**Type:** Private Sub  
**Lines:** 5  

**Calls:** IsLoaded, Form_Close

### OKButton_Click

**Type:** Private Sub  
**Lines:** 31  

**Calls:** OKButton_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (6 If statements)

### CancelButton_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CancelButton_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### ReportType_AfterUpdate

**Type:** Private Sub  
**Lines:** 23  

**Calls:** ReportType_AfterUpdate

