# Module: Form_Lump Sum Allocation

**Type:** Form  
**Lines of Code:** 246  
**Source:** `ms_access_files\garnet\Forms\Frm Lump Sum Allocation.txt`

## Dependencies

**Module Dependencies:**
- CompRecSet
- PgmYrHistRecSet
- RecSet
- PgmYrRecSet
- Actdatabase
- CompHistRecSet
- PrinProjRecSet

**Tables Accessed:**
- RecSet
- PgmYrRecSet
- Temp
- CompHistRecSet
- Entrepreneur
- Else
- End
- PrinProjRecSet

**Forms Referenced:**
- Frm

## Procedures

### UpdateNumber

**Type:** Public Sub  
**Lines:** 20  

**Calls:** UpdateNumber, OpenRecordset

### DeleteRecs_Click

**Type:** Private Sub  
**Lines:** 19  

**Calls:** DeleteRecs_Click, Column, Selected

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### DoTheAllocation_Click

**Type:** Private Sub  
**Lines:** 169  

**Calls:** Fields, OpenRecordset, DoTheAllocation_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (16 If statements)
- ⚠️ Large procedure (169 lines)

### Form_Close

**Type:** Private Sub  
**Lines:** 8  

**Calls:** IsLoaded, Form_Close

### Form_Open

**Type:** Private Sub  
**Lines:** 6  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

