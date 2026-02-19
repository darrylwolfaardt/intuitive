# Module: Form_mnt Mainform

**Type:** Form  
**Lines of Code:** 156  
**Source:** `ms_access_files\vanadium\Forms\mnt Mainform.txt`

## Dependencies


**Tables Accessed:**
- 1000
- Me
- tblDescriptions

## Procedures

### Command8_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** Command8_Click

### cmdFilter_Click

**Type:** Private Sub  
**Lines:** 8  

**Calls:** cmdFilter_Click

**Complexity Notes:**
- ⚠️ Uses On Error Resume Next

### cmdFilterClear_Click

**Type:** Private Sub  
**Lines:** 5  

**Calls:** cmdFilterClear_Click

### dMntSelect_AfterUpdate

**Type:** Private Sub  
**Lines:** 33  

**Calls:** Val, DLookup, InStr, dMntSelect_AfterUpdate, Nz, WHERE

**Complexity Notes:**
- ⚠️ High branching (6 If statements)

### dMntSelect_GotFocus

**Type:** Private Sub  
**Lines:** 3  

**Calls:** dMntSelect_GotFocus

### Form_Open

**Type:** Private Sub  
**Lines:** 28  
**Parameters:** `Cancel As Integer`  

**Calls:** Val, DLookup, Form_Open, Nz, WHERE

### CreateDefaultUser

**Type:** Public Function  
**Lines:** 69  

**Calls:** CreateDefaultUser

**Complexity Notes:**
- ⚠️ High branching (7 If statements)

