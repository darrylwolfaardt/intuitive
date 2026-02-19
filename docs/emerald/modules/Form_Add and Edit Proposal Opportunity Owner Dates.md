# Module: Form_Add and Edit Proposal Opportunity Owner Dates

**Type:** Form  
**Lines of Code:** 114  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Proposal Opportunity Owner Dates.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- RecSet

**Tables Accessed:**
- RecSet
- Proposal
- Qry

**Forms Referenced:**
- Frm

## Procedures

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 95  

**Calls:** SendOutlookMessage, Fields, CloseFOrm_Click, OpenRecordset

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (9 If statements)

### Latest_Date_to_Client_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Latest_Date_to_Client_AfterUpdate, WriteProposalRevisionHistoryRecord

### Signoff_Send_Date_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Signoff_Send_Date_AfterUpdate, WriteProposalRevisionHistoryRecord

