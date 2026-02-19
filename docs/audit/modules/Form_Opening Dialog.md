# Module: Form_Opening Dialog

**Type:** Form  
**Lines of Code:** 97  
**Source:** `ms_access_files\audit\Forms\Frm Opening Dialog.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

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
**Lines:** 45  

**Calls:** Password_AfterUpdate, Fields, StringsSameCase, OpenRecordset

### Username_AfterUpdate

**Type:** Private Sub  
**Lines:** 20  

**Calls:** WHERE, Username_AfterUpdate, Fields, OpenRecordset

