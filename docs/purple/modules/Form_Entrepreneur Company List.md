# Module: Form_Entrepreneur Company List

**Type:** Form  
**Lines of Code:** 160  
**Source:** `ms_access_files\purple\Forms\Frm Entrepreneur Company List.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- RecSet
- this
- Qry
- Entrepreneur
- Entrepreneurs

**Forms Referenced:**
- Frm

## Procedures

### UpdateList

**Type:** Public Sub  
**Lines:** 22  

**Calls:** UpdateList, Chr

### AddCompany_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** AddCompany_Click

### AddCompanyto_Entrepreneur_Click

**Type:** Private Sub  
**Lines:** 9  

**Calls:** IsLoaded, AddCompanyto_Entrepreneur_Click

### CompanyList_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CompanyList_AfterUpdate

### CompanyList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** CompanyList_DblClick

### CompanyList_KeyDown

**Type:** Private Sub  
**Lines:** 36  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** OpenRecordset, CompanyList_KeyDown, WHERE

**Complexity Notes:**
- ⚠️ High branching (6 If statements)

### EntrepreneurList_KeyDown

**Type:** Private Sub  
**Lines:** 22  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** OpenRecordset, EntrepreneurList_KeyDown, Fields, WHERE

### Form_Close

**Type:** Private Sub  
**Lines:** 21  

**Calls:** IsLoaded, Form_Close

### Form_Open

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### StrCriteria1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** StrCriteria1_AfterUpdate

