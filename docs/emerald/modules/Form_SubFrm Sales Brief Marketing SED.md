# Module: Form_SubFrm Sales Brief Marketing SED

**Type:** Form  
**Lines of Code:** 143  
**Source:** `ms_access_files\emerald\Forms\SubFrm Sales Brief Marketing SED.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- RecSet

**Tables Accessed:**
- LkUp
- Candidates
- SED

**Forms Referenced:**
- Frm

## Procedures

### Info_Session_Type_AfterUpdate

**Type:** Private Sub  
**Lines:** 10  

**Calls:** WriteRevisionHistoryRecord, Info_Session_Type_AfterUpdate

### Launch_Required_AfterUpdate

**Type:** Private Sub  
**Lines:** 14  

**Calls:** WriteRevisionHistoryRecord, Launch_Required_AfterUpdate

### UpdateCandidatesSourcedFromSED

**Type:** Public Sub  
**Lines:** 15  

**Calls:** UpdateCandidatesSourcedFromSED

### Marketing_Campaign_Required_AfterUpdate

**Type:** Private Sub  
**Lines:** 6  

**Calls:** WriteRevisionHistoryRecord, Forms, Marketing_Campaign_Required_AfterUpdate

### Marketing_Contact_Email_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteRevisionHistoryRecord, Marketing_Contact_Email_AfterUpdate

### Marketing_Contact_Name_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Marketing_Contact_Name_AfterUpdate, WriteRevisionHistoryRecord

### Marketing_Contact_Phone_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteRevisionHistoryRecord, Marketing_Contact_Phone_AfterUpdate

### PR_Type_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** PR_Type_AfterUpdate, WriteRevisionHistoryRecord

### Principal_Campaign_Branded_AfterUpdate

**Type:** Private Sub  
**Lines:** 46  

**Calls:** Forms, WriteRevisionHistoryRecord, Principal_Campaign_Branded_AfterUpdate, Fields, OpenRecordset

**Complexity Notes:**
- ⚠️ High branching (6 If statements)

### Principal_Launch_Budget_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteRevisionHistoryRecord, Principal_Launch_Budget_AfterUpdate

### Raizcorp_Launch_Budget_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteRevisionHistoryRecord, Raizcorp_Launch_Budget_AfterUpdate

### Who_Arranges_Launch_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteRevisionHistoryRecord, Who_Arranges_Launch_AfterUpdate

