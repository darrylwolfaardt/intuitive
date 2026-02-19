# Module: Form_Sales Brief List

**Type:** Form  
**Lines of Code:** 552  
**Source:** `ms_access_files\gateway\Forms\Frm Sales Brief List.txt`

## Dependencies

**Module Dependencies:**
- SalesMultiRecSet
- TempRecSet
- RecSet
- PrinRecSet
- NewRecSet
- IndRecSet
- PillarRecSet
- Actdatabase
- QryRecSet
- SalesRecSet

**Tables Accessed:**
- Sales
- SalesMultiRecSet
- Principal
- Qry
- End
- the
- NewRecSet
- Temp
- NewPPID
- If
- Application
- to
- Forms
- both
- QryRecSet

**Forms Referenced:**
- Frm

## Procedures

### UpdateSalesBrief

**Type:** Public Sub  
**Lines:** 502  
**Parameters:** `SBID As Long, PPID As Long`  

**Calls:** SavePPPID, OpenRecordset, Affidavit, UpdateSalesBrief, Fields, SalesRecSet

**Complexity Notes:**
- ⚠️ High branching (31 If statements)
- ⚠️ Large procedure (502 lines)

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CloseFOrm_Click

### EditAllocations_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** EditAllocations_Click

### Form_Open

**Type:** Private Sub  
**Lines:** 3  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### PrincipalProjects_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** PrincipalProjects_Click

### SalesBriefList_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** SalesBriefList_AfterUpdate

### TransferSalesBrief_Click

**Type:** Private Sub  
**Lines:** 23  

**Calls:** Column, OpenRecordset, UpdateSalesBrief, Fields, TransferSalesBrief_Click

