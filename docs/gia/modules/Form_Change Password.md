# Module: Form_Change Password

**Type:** Form  
**Lines of Code:** 138  
**Source:** `ms_access_files\gia\Forms\Frm Change Password.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- ActDatabase

**Tables Accessed:**
- MsgBox
- DatabaseUsers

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

**Calls:** CurrentPassword_AfterUpdate, OpenRecordset, StringsSameCase, Fields

### Form_Open

**Type:** Private Sub  
**Lines:** 6  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### NewPassword_AfterUpdate

**Type:** Private Sub  
**Lines:** 32  

**Calls:** CheckForSpecial, NewPassword_AfterUpdate, CheckForUpper, CheckForNumber

### OKButton_Click

**Type:** Private Sub  
**Lines:** 52  

**Calls:** Fields, OpenRecordset, OKButton_Click, StringsSameCase

