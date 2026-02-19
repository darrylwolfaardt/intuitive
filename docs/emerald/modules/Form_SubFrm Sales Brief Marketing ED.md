# Module: Form_SubFrm Sales Brief Marketing ED

**Type:** Form  
**Lines of Code:** 109  
**Source:** `ms_access_files\emerald\Forms\SubFrm Sales Brief Marketing ED.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- RecSet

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

### Marketing_Campaign_Required_AfterUpdate

**Type:** Private Sub  
**Lines:** 6  

**Calls:** WriteRevisionHistoryRecord, Forms, Marketing_Campaign_Required_AfterUpdate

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

