# Module: Form_Opening Dialog

**Type:** Form  
**Lines of Code:** 103  
**Source:** `ms_access_files\topaz\Forms\Frm Opening Dialog.txt`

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
**Lines:** 46  

**Calls:** Fields, Password_AfterUpdate, StringsSameCase, OpenRecordset

### Username_AfterUpdate

**Type:** Private Sub  
**Lines:** 24  

**Calls:** WHERE, Username_AfterUpdate, Fields, OpenRecordset

