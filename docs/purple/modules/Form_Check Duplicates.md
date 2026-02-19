# Module: Form_Check Duplicates

**Type:** Form  
**Lines of Code:** 108  
**Source:** `ms_access_files\purple\Forms\Frm Check Duplicates.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- Entrepreneur
- Qry
- Entrepreneurs

## Procedures

### UpdateNumber

**Type:** Public Sub  
**Lines:** 20  

**Calls:** OpenRecordset, UpdateNumber

### EntrepreneurList_DblClick

**Type:** Private Sub  
**Lines:** 7  
**Parameters:** `Cancel As Integer`  

**Calls:** EntrepreneurList_DblClick

### EntrepreneurList_KeyDown

**Type:** Private Sub  
**Lines:** 56  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** OpenRecordset, EntrepreneurList_KeyDown, Fields, DeleteEntrepreneur

**Complexity Notes:**
- ⚠️ High branching (9 If statements)

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### Form_Open

**Type:** Private Sub  
**Lines:** 3  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

