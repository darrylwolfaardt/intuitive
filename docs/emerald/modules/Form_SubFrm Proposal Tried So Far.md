# Module: Form_SubFrm Proposal Tried So Far

**Type:** Form  
**Lines of Code:** 36  
**Source:** `ms_access_files\emerald\Forms\SubFrm Proposal Tried So Far.txt`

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

### Proposal_Tried_So_Far_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Proposal_Tried_So_Far_AfterUpdate, WriteProposalRevisionHistoryRecord

