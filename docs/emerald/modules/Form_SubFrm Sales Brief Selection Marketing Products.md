# Module: Form_SubFrm Sales Brief Selection Marketing Products

**Type:** Form  
**Lines of Code:** 194  
**Source:** `ms_access_files\emerald\Forms\SubFrm Sales Brief Selection Marketing Products.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- RecSet
- MktRecSet

**Tables Accessed:**
- MktRecSet
- this
- Sales
- the

**Forms Referenced:**
- Frm

## Procedures

### BBBEE_Pillar_AfterUpdate

**Type:** Private Sub  
**Lines:** 38  

**Calls:** WriteRevisionHistoryRecord, BBBEE_Pillar_AfterUpdate

### DeleteRec_Click

**Type:** Private Sub  
**Lines:** 85  

**Calls:** DeleteRec_Click, WriteRevisionHistoryRecord, Fields, OpenRecordset

**Complexity Notes:**
- ⚠️ High branching (10 If statements)

### Form_AfterInsert

**Type:** Private Sub  
**Lines:** 36  

**Calls:** Fields, Form_AfterInsert, OpenRecordset

### Form_AfterUpdate

**Type:** Private Sub  
**Lines:** 8  

**Calls:** Form_AfterUpdate

### Product_ID_AfterUpdate

**Type:** Private Sub  
**Lines:** 10  

**Calls:** WriteRevisionHistoryRecord, Product_ID_AfterUpdate

### Sponsorship_Amount_AfterUpdate

**Type:** Private Sub  
**Lines:** 6  

**Calls:** WriteRevisionHistoryRecord, Sponsorship_Amount_AfterUpdate

