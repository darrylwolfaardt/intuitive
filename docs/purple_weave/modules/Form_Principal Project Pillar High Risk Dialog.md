# Module: Form_Principal Project Pillar High Risk Dialog

**Type:** Form  
**Lines of Code:** 70  
**Source:** `ms_access_files\purple_weave\Forms\Frm Principal Project Pillar High Risk Dialog.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- RecSet

**Tables Accessed:**
- End
- Principal

**Forms Referenced:**
- Frm

## Procedures

### Form_Close

**Type:** Private Sub  
**Lines:** 12  

**Calls:** Form_Close, IsLoaded

### Form_Open

**Type:** Private Sub  
**Lines:** 4  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### OKButton_Click

**Type:** Private Sub  
**Lines:** 39  

**Calls:** Column, Fields, OKButton_Click, OpenRecordset

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### Principal_Projet_Status_ID_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** Principal_Projet_Status_ID_AfterUpdate

