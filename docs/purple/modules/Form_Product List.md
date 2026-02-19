# Module: Form_Product List

**Type:** Form  
**Lines of Code:** 99  
**Source:** `ms_access_files\purple\Forms\Frm Product List.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase

**Tables Accessed:**
- Product
- Products
- End
- Principal
- Entrepreneur
- Entrepreneurs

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

### EditPipeline_Click

**Type:** Private Sub  
**Lines:** 7  

**Calls:** EditPipeline_Click

### ProductList_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** ProductList_AfterUpdate

### ProductList_DblClick

**Type:** Private Sub  
**Lines:** 7  
**Parameters:** `Cancel As Integer`  

**Calls:** ProductList_DblClick

### ProductList_KeyDown

**Type:** Private Sub  
**Lines:** 53  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** ProductList_KeyDown, OpenRecordset

**Complexity Notes:**
- ⚠️ High branching (8 If statements)

