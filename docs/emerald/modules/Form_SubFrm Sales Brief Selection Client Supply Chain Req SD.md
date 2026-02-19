# Module: Form_SubFrm Sales Brief Selection Client Supply Chain Req SD

**Type:** Form  
**Lines of Code:** 36  
**Source:** `ms_access_files\emerald\Forms\SubFrm Sales Brief Selection Client Supply Chain Req SD.txt`

## Dependencies


**Tables Accessed:**
- Sales

**Forms Referenced:**
- Frm

## Procedures

### Client_Supply_Chain_Requirement_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteRevisionHistoryRecord, Client_Supply_Chain_Requirement_AfterUpdate

### DeleteRec_Click

**Type:** Private Sub  
**Lines:** 17  

**Calls:** DeleteRec_Click, WriteRevisionHistoryRecord

### Form_BeforeUpdate

**Type:** Private Sub  
**Lines:** 6  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_BeforeUpdate

