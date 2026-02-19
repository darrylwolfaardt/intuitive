# Module: Form_Marketing Lead Report Date Dialog

**Type:** Form  
**Lines of Code:** 100  
**Source:** `ms_access_files\topaz\Forms\Frm Marketing Lead Report Date Dialog.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- QryDef
- TblRecSet
- RecSet

**Tables Accessed:**
- RecSet
- Temp

**Forms Referenced:**
- Frm

## Procedures

### PopulateTempLeads

**Type:** Public Sub  
**Lines:** 37  

**Calls:** PopulateTempLeads, QueryDefs, Fields, OpenRecordset, Eval

### OKButton_Click

**Type:** Private Sub  
**Lines:** 39  

**Calls:** OKButton_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (6 If statements)

### CancelButton_Click

**Type:** Private Sub  
**Lines:** 16  

**Calls:** IsLoaded, CancelButton_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

