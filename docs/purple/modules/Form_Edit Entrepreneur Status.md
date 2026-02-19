# Module: Form_Edit Entrepreneur Status

**Type:** Form  
**Lines of Code:** 470  
**Source:** `ms_access_files\purple\Forms\Frm Edit Entrepreneur Status.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- the
- RecSet
- Entrepreneurs
- Entrepreneur

**Forms Referenced:**
- Frm

## Procedures

### DisplayStatusNotes

**Type:** Private Sub  
**Lines:** 7  

**Calls:** DisplayStatusNotes

### SaveTheChanges

**Type:** Private Sub  
**Lines:** 87  

**Calls:** SaveTheChanges, Year, OpenRecordset, Fields

**Complexity Notes:**
- ⚠️ High branching (10 If statements)

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 40  

**Calls:** CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### Form_Open

**Type:** Private Sub  
**Lines:** 32  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### Override_Status_Rules_AfterUpdate

**Type:** Private Sub  
**Lines:** 4  

**Calls:** Override_Status_Rules_AfterUpdate

### Pipeline_ID_AfterUpdate

**Type:** Private Sub  
**Lines:** 4  

**Calls:** Pipeline_ID_AfterUpdate

### MoreThanThreeFollowUp

**Type:** Private Function  
**Lines:** 26  
**Returns:** Boolean  

**Calls:** OpenRecordset, MoreThanThreeFollowUp

### Process_Status_ID_AfterUpdate

**Type:** Private Sub  
**Lines:** 255  

**Calls:** Process_Status_ID_AfterUpdate, Column

**Complexity Notes:**
- ⚠️ High branching (59 If statements)
- ⚠️ Uses SendKeys
- ⚠️ Large procedure (255 lines)

