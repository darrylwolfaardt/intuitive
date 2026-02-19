# Module: Form_People Admin Information

**Type:** Form  
**Lines of Code:** 93  
**Source:** `ms_access_files\ruby\Forms\Frm People Admin Information.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- People

**Forms Referenced:**
- Frm

## Procedures

### AddAdminInformation_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** AddAdminInformation_Click

### AdminInformationList_DblClick

**Type:** Private Sub  
**Lines:** 31  
**Parameters:** `Cancel As Integer`  

**Calls:** Fields, AdminInformationList_DblClick, OpenRecordset

### AdminInformationList_KeyDown

**Type:** Private Sub  
**Lines:** 14  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** AdminInformationList_KeyDown

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 31  

**Calls:** CloseForm_Click, IsLoaded

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (6 If statements)

### Form_Open

**Type:** Private Sub  
**Lines:** 3  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

