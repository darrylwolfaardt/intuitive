# Module: Form_SubFrm Proposal Top Priorities

**Type:** Form  
**Lines of Code:** 54  
**Source:** `ms_access_files\emerald\Forms\SubFrm Proposal Top Priorities.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase

**Tables Accessed:**
- Proposal

**Forms Referenced:**
- Frm

## Procedures

### DeleteRec_Click

**Type:** Private Sub  
**Lines:** 20  

**Calls:** DeleteRec_Click, WriteProposalRevisionHistoryRecord

### Proposal_Top_Priority_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Proposal_Top_Priority_AfterUpdate, WriteProposalRevisionHistoryRecord

### Proposal_Top_Priority_Ranking_AfterUpdate

**Type:** Private Sub  
**Lines:** 21  

**Calls:** WriteProposalRevisionHistoryRecord, Proposal_Top_Priority_Ranking_AfterUpdate, OpenRecordset

