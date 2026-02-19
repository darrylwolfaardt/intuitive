# Module: Form_Enter Principal Project Name

**Type:** Form  
**Lines of Code:** 458  
**Source:** `ms_access_files\gateway\Forms\Frm Enter Principal Project Name.txt`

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
- Frm
- SalesMultiRecSet
- Qry
- End
- RecSet
- NewRecSet
- the
- Temp
- StrCriteria
- to
- Forms
- both

**Forms Referenced:**
- Frm

## Procedures

### TransferSalesBrief

**Type:** Public Sub  
**Lines:** 381  
**Parameters:** `SBID As Long`  

**Calls:** TransferSalesBrief, Affidavit, OpenRecordset, Fields, SalesRecSet

**Complexity Notes:**
- ⚠️ High branching (21 If statements)
- ⚠️ Large procedure (381 lines)

### CancelForm_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CancelForm_Click

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 20  

**Calls:** CloseFOrm_Click, TransferSalesBrief

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### Form_Open

**Type:** Private Sub  
**Lines:** 44  
**Parameters:** `Cancel As Integer`  

**Calls:** DateSerial, OpenRecordset, Fields, Form_Open

