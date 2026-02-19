# Module: Form_Opening Dialog

**Type:** Form  
**Lines of Code:** 109  
**Source:** `ms_access_files\gia\Forms\Frm Opening Dialog.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- ActDatabase

**Tables Accessed:**
- DatabaseUsers

**Forms Referenced:**
- Frm

## Procedures

### CancelButton_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CancelButton_Click

### Form_Open

**Type:** Private Sub  
**Lines:** 16  
**Parameters:** `Cancel As Integer`  

**Calls:** Fields, OpenRecordset, Form_Open

### Password_AfterUpdate

**Type:** Private Sub  
**Lines:** 52  

**Calls:** Fields, OpenRecordset, Password_AfterUpdate, StringsSameCase

**Complexity Notes:**
- ⚠️ High branching (6 If statements)

### Username_AfterUpdate

**Type:** Private Sub  
**Lines:** 24  

**Calls:** Username_AfterUpdate, WHERE, OpenRecordset, Fields

