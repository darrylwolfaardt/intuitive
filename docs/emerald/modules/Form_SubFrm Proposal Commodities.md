# Module: Form_SubFrm Proposal Commodities

**Type:** Form  
**Lines of Code:** 36  
**Source:** `ms_access_files\emerald\Forms\SubFrm Proposal Commodities.txt`

## Dependencies


**Tables Accessed:**
- Proposal

**Forms Referenced:**
- Frm

## Procedures

### DeleteRec_Click

**Type:** Private Sub  
**Lines:** 17  

**Calls:** DeleteRec_Click, WriteProposalRevisionHistoryRecord

### Form_BeforeUpdate

**Type:** Private Sub  
**Lines:** 6  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_BeforeUpdate

### Proposal_Commodity_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Proposal_Commodity_AfterUpdate

