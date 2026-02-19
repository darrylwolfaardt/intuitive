# Module: Form_Add and Edit Proposal Department Dates

**Type:** Form  
**Lines of Code:** 164  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Proposal Department Dates.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- RecSet

**Tables Accessed:**
- form
- it
- history
- Qry
- proposal

**Forms Referenced:**
- Frm

## Procedures

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 134  

**Calls:** Controls, SendOutlookMessage, CloseFOrm_Click, Fields, OpenRecordset

**Complexity Notes:**
- ⚠️ Uses On Error Resume Next
- ⚠️ Contains GoTo statements
- ⚠️ High branching (11 If statements)
- ⚠️ Large procedure (134 lines)

### Date_Proposal_Needed_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Date_Proposal_Needed_AfterUpdate

### Latest_Date_to_Client_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Latest_Date_to_Client_AfterUpdate, WriteProposalRevisionHistoryRecord

### Proposal_Provided_In_Advance_AfterUpdate

**Type:** Private Sub  
**Lines:** 12  

**Calls:** WriteProposalRevisionHistoryRecord, Proposal_Provided_In_Advance_AfterUpdate

