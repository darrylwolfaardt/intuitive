# Module: Form_Opening Dialog

**Type:** Form  
**Lines of Code:** 112  
**Source:** `ms_access_files\purple\Forms\Frm Opening Dialog.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase
- PRecSet

**Tables Accessed:**
- DatabaseUsers
- Delivery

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
**Lines:** 60  

**Calls:** StringsSameCase, OpenRecordset, Fields, Password_AfterUpdate

**Complexity Notes:**
- ⚠️ High branching (7 If statements)

### Username_AfterUpdate

**Type:** Private Sub  
**Lines:** 20  

**Calls:** Username_AfterUpdate, OpenRecordset, Fields, WHERE

