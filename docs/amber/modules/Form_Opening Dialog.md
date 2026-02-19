# Module: Form_Opening Dialog

**Type:** Form  
**Lines of Code:** 125  
**Source:** `ms_access_files\amber\Forms\Frm Opening Dialog.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- PRecSet
- Actdatabase

**Tables Accessed:**
- Delivery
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

**Calls:** Form_Open, OpenRecordset, Fields

### Password_AfterUpdate

**Type:** Private Sub  
**Lines:** 61  

**Calls:** Fields, StringsSameCase, OpenRecordset, Password_AfterUpdate

**Complexity Notes:**
- ⚠️ High branching (7 If statements)

### Username_AfterUpdate

**Type:** Private Sub  
**Lines:** 24  

**Calls:** WHERE, Username_AfterUpdate, OpenRecordset, Fields

### Username_KeyDown

**Type:** Private Sub  
**Lines:** 6  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** Username_KeyDown

