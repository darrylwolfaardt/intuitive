# Module: Form_Add and Edit Proposal Products

**Type:** Form  
**Lines of Code:** 50  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Proposal Products.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- RecSet

**Tables Accessed:**
- RecSet

**Forms Referenced:**
- Frm

## Procedures

### AddToProposal_Click

**Type:** Private Sub  
**Lines:** 22  

**Calls:** WriteProposalRevisionHistoryRecord, Fields, AddToProposal_Click, OpenRecordset

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### Form_Close

**Type:** Private Sub  
**Lines:** 5  

**Calls:** IsLoaded, Form_Close

