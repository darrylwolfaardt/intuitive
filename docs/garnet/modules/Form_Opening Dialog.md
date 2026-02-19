# Module: Form_Opening Dialog

**Type:** Form  
**Lines of Code:** 160  
**Source:** `ms_access_files\garnet\Forms\Frm Opening Dialog.txt`

## Dependencies

**Module Dependencies:**
- db
- PRecSet
- RecSet
- Actdatabase
- rs

**Tables Accessed:**
- ApplicationVersions
- Delivery
- DatabaseUsers
- your
- the

**Forms Referenced:**
- Frm

## Procedures

### CancelButton_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CancelButton_Click

### Form_Open

**Type:** Private Sub  
**Lines:** 56  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### Password_AfterUpdate

**Type:** Private Sub  
**Lines:** 61  

**Calls:** Fields, Password_AfterUpdate, StringsSameCase, OpenRecordset

**Complexity Notes:**
- ⚠️ High branching (7 If statements)

### Username_AfterUpdate

**Type:** Private Sub  
**Lines:** 24  

**Calls:** Username_AfterUpdate, WHERE, OpenRecordset, Fields

