# Module: Mod Populate Temp Table

**Type:** Standard  
**Lines of Code:** 341  
**Source:** `ms_access_files\purple\Modules\Mod Populate Temp Table.bas`

## Dependencies

**Module Dependencies:**
- RecSet
- QryDef
- TblRecSet
- Actdatabase
- RecSetTwo
- PipeRecSet

**Tables Accessed:**
- RecSet
- Qry
- PipeRecSet
- End
- Temp
- Loop

**Forms Referenced:**
- Frm

## Procedures

### PopulateAvgDaysStepTable

**Type:** Public Sub  
**Lines:** 44  

**Calls:** OpenRecordset, Eval, PopulateAvgDaysStepTable, Fields, QueryDefs

### PopulateRaizcorpPossiblesTempTable

**Type:** Public Sub  
**Lines:** 42  

**Calls:** DateAdd, PopulateRaizcorpPossiblesTempTable, OpenRecordset, Fields

### PopulatePurpleMeetingStepTable

**Type:** Public Sub  
**Lines:** 50  

**Calls:** OpenRecordset, PopulatePurpleMeetingStepTable, Fields

### PopulateTempStepsSkippedErrors

**Type:** Public Sub  
**Lines:** 123  

**Calls:** OpenRecordset, Eval, PopulateTempStepsSkippedErrors, Fields, QueryDefs

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (11 If statements)
- ⚠️ Large procedure (123 lines)

### PopulateStepTableForSummaryReport

**Type:** Public Sub  
**Lines:** 76  

**Calls:** OpenRecordset, Eval, Fields, PopulateStepTableForSummaryReport, QueryDefs

