# Module: Form_View and Edit Monthly Billings

**Type:** Form  
**Lines of Code:** 89  
**Source:** `ms_access_files\garnet\Forms\Frm View and Edit Monthly Billings.txt`

## Dependencies


**Tables Accessed:**
- Entrepreneur
- Qry

**Forms Referenced:**
- Frm

## Procedures

### UpdateList

**Type:** Public Sub  
**Lines:** 16  

**Calls:** UpdateList

### AddMonthlyBilling_Click

**Type:** Private Sub  
**Lines:** 9  

**Calls:** AddMonthlyBilling_Click, Column

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### CompanyList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** CompanyList_DblClick

### CompanyList_KeyDown

**Type:** Private Sub  
**Lines:** 12  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** CompanyList_KeyDown

### CriteriaCombo1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CriteriaCombo1_AfterUpdate

### Filter1_AfterUpdate

**Type:** Private Sub  
**Lines:** 13  

**Calls:** Filter1_AfterUpdate

### Form_Close

**Type:** Private Sub  
**Lines:** 5  

**Calls:** IsLoaded, Form_Close

