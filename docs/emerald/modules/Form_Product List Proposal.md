# Module: Form_Product List Proposal

**Type:** Form  
**Lines of Code:** 80  
**Source:** `ms_access_files\emerald\Forms\Frm Product List Proposal.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase

**Tables Accessed:**
- Proposal
- Product
- Sales
- Qry
- Products

**Forms Referenced:**
- Frm

## Procedures

### AddProduct_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** AddProduct_Click

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### ProductList_AfterUpdate

**Type:** Private Sub  
**Lines:** 4  

**Calls:** ProductList_AfterUpdate

### ProductList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** ProductList_DblClick

### ProductList_KeyDown

**Type:** Private Sub  
**Lines:** 43  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** ProductList_KeyDown, OpenRecordset

**Complexity Notes:**
- ⚠️ High branching (7 If statements)

