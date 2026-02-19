# Module: Form_Begin New Product

**Type:** Form  
**Lines of Code:** 186  
**Source:** `ms_access_files\vanadium\Forms\Frm Begin New Product.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- ActDatabase
- NewRecSet

**Tables Accessed:**
- RecSet
- Jade
- Principal
- Purple

**Forms Referenced:**
- Frm

## Procedures

### InitialiseRecord

**Type:** Public Sub  
**Lines:** 130  
**Parameters:** `ProdID As Long`  

**Calls:** OpenRecordset, Fields, InitialiseRecord

**Complexity Notes:**
- ⚠️ Large procedure (130 lines)

### CancelButton_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CancelButton_Click

### OKButton_Click

**Type:** Private Sub  
**Lines:** 45  

**Calls:** OpenRecordset, Selected, CInt, OKButton_Click, Column, Fields, Nz, InitialiseRecord

