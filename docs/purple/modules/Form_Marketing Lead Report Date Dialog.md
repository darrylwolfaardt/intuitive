# Module: Form_Marketing Lead Report Date Dialog

**Type:** Form  
**Lines of Code:** 106  
**Source:** `ms_access_files\purple\Forms\Frm Marketing Lead Report Date Dialog.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase
- QryDef
- TblRecSet

**Tables Accessed:**
- RecSet
- Temp

**Forms Referenced:**
- Frm

## Procedures

### PopulateTempLeads

**Type:** Public Sub  
**Lines:** 37  

**Calls:** OpenRecordset, Eval, Fields, QueryDefs, PopulateTempLeads

### OKButton_Click

**Type:** Private Sub  
**Lines:** 45  

**Calls:** OKButton_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (8 If statements)

### CancelButton_Click

**Type:** Private Sub  
**Lines:** 16  

**Calls:** IsLoaded, CancelButton_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

