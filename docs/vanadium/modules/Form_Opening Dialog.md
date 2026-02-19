# Module: Form_Opening Dialog

**Type:** Form  
**Lines of Code:** 74  
**Source:** `ms_access_files\vanadium\Forms\Frm Opening Dialog.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- ActDatabase

**Tables Accessed:**
- DatabaseUsersVanadium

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

**Calls:** OpenRecordset, Form_Open, Fields

### Password_AfterUpdate

**Type:** Private Sub  
**Lines:** 45  

**Calls:** OpenRecordset, StringsSameCase, Fields, Password_AfterUpdate

