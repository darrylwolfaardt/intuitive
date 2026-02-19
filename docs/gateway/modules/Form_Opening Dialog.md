# Module: Form_Opening Dialog

**Type:** Form  
**Lines of Code:** 115  
**Source:** `ms_access_files\gateway\Forms\Frm Opening Dialog.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- RecSet

**Tables Accessed:**
- your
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
**Lines:** 34  
**Parameters:** `Cancel As Integer`  

**Calls:** OpenRecordset, Fields, Form_Open

### Password_AfterUpdate

**Type:** Private Sub  
**Lines:** 45  

**Calls:** Password_AfterUpdate, OpenRecordset, StringsSameCase, Fields

### Username_AfterUpdate

**Type:** Private Sub  
**Lines:** 20  

**Calls:** WHERE, OpenRecordset, Fields, Username_AfterUpdate

