# Module: Form_SubFrm Sales Brief Bookkeeping Process Description

**Type:** Form  
**Lines of Code:** 36  
**Source:** `ms_access_files\emerald\Forms\SubFrm Sales Brief Bookkeeping Process Description.txt`

## Dependencies


**Tables Accessed:**
- Sales

**Forms Referenced:**
- Frm

## Procedures

### Bookkeeping_Process_Description_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteRevisionHistoryRecord, Bookkeeping_Process_Description_AfterUpdate

### DeleteRec_Click

**Type:** Private Sub  
**Lines:** 17  

**Calls:** DeleteRec_Click, WriteRevisionHistoryRecord

### Form_BeforeUpdate

**Type:** Private Sub  
**Lines:** 6  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_BeforeUpdate

