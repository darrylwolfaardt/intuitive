# Module: Form_SubFrm Proposal Pillars

**Type:** Form  
**Lines of Code:** 38  
**Source:** `ms_access_files\emerald\Forms\SubFrm Proposal Pillars.txt`

## Dependencies


**Tables Accessed:**
- Proposal

**Forms Referenced:**
- Frm

## Procedures

### DeleteRec_Click

**Type:** Private Sub  
**Lines:** 20  

**Calls:** DeleteRec_Click, WriteProposalRevisionHistoryRecord

### Pillar_ID_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Pillar_ID_AfterUpdate

### Pillar_Other_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Pillar_Other_AfterUpdate

