# Module: Form_Edit Company Allocation

**Type:** Form  
**Lines of Code:** 160  
**Source:** `ms_access_files\garnet\Forms\Frm Edit Company Allocation.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- RecSet

**Tables Accessed:**
- Entrepreneur
- Entrepreneurs
- RecSet

**Forms Referenced:**
- Frm

## Procedures

### AddExtraSponsor_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** AddExtraSponsor_Click

### AddProgrammeYear_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** AddProgrammeYear_Click

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 14  

**Calls:** CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### Company_Delivery_Location_ID_AfterUpdate

**Type:** Private Sub  
**Lines:** 23  

**Calls:** Fields, Company_Delivery_Location_ID_AfterUpdate, OpenRecordset

### EditCompany_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** EditCompany_Click

### EditCompanyStatus_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** EditCompanyStatus_Click

### ExtraSponsorList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** ExtraSponsorList_DblClick

### ExtraSponsorList_KeyDown

**Type:** Private Sub  
**Lines:** 28  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** OpenRecordset, ExtraSponsorList_KeyDown

### Form_Close

**Type:** Private Sub  
**Lines:** 12  

**Calls:** IsLoaded, Form_Close

### Form_Open

**Type:** Private Sub  
**Lines:** 23  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### PrincipalProjectList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** PrincipalProjectList_DblClick

### PrincipalProjectList_KeyDown

**Type:** Private Sub  
**Lines:** 21  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** PrincipalProjectList_KeyDown

**Complexity Notes:**
- ⚠️ High branching (6 If statements)

