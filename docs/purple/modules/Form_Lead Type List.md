# Module: Form_Lead Type List

**Type:** Form  
**Lines of Code:** 92  
**Source:** `ms_access_files\purple\Forms\Frm Lead Type List.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase

**Tables Accessed:**
- Qry
- Lead
- Entrepreneurs

**Forms Referenced:**
- Frm

## Procedures

### UpdateList

**Type:** Public Sub  
**Lines:** 25  

**Calls:** UpdateList, Chr

### AddLeadType_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** AddLeadType_Click

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### LeadTypeList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** LeadTypeList_DblClick

### LeadTypeList_KeyDown

**Type:** Private Sub  
**Lines:** 30  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** LeadTypeList_KeyDown, OpenRecordset, WHERE

**Complexity Notes:**
- ⚠️ High branching (6 If statements)

### StrCriteria1_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** StrCriteria1_AfterUpdate

