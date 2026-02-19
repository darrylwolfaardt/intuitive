# Module: Form_Change Password

**Type:** Form  
**Lines of Code:** 138  
**Source:** `ms_access_files\purple\Forms\Frm Change Password.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- DatabaseUsers
- MsgBox

**Forms Referenced:**
- Frm

## Procedures

### CancelButton_Click

**Type:** Private Sub  
**Lines:** 7  

**Calls:** CancelButton_Click

### CurrentPassword_AfterUpdate

**Type:** Private Sub  
**Lines:** 30  

**Calls:** CurrentPassword_AfterUpdate, StringsSameCase, OpenRecordset, Fields

### Form_Open

**Type:** Private Sub  
**Lines:** 6  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### NewPassword_AfterUpdate

**Type:** Private Sub  
**Lines:** 32  

**Calls:** CheckForNumber, CheckForUpper, NewPassword_AfterUpdate, CheckForSpecial

### OKButton_Click

**Type:** Private Sub  
**Lines:** 52  

**Calls:** Fields, OKButton_Click, OpenRecordset, StringsSameCase

