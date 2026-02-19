# Module: Form_Opening Dialog

**Type:** Form  
**Lines of Code:** 97  
**Source:** `ms_access_files\purple_weave\Forms\Frm Opening Dialog.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- RecSet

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

**Calls:** Fields, Form_Open, OpenRecordset

### Password_AfterUpdate

**Type:** Private Sub  
**Lines:** 45  

**Calls:** Fields, StringsSameCase, Password_AfterUpdate, OpenRecordset

### Username_AfterUpdate

**Type:** Private Sub  
**Lines:** 20  

**Calls:** Username_AfterUpdate, WHERE, Fields, OpenRecordset

