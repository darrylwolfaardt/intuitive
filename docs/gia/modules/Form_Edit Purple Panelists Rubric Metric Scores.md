# Module: Form_Edit Purple Panelists Rubric Metric Scores

**Type:** Form  
**Lines of Code:** 216  
**Source:** `ms_access_files\gia\Forms\Frm Edit Purple Panelists Rubric Metric Scores.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- HistRecSet
- ActDatabase

**Tables Accessed:**
- Entrepreneurs
- RecSet
- HistRecSet
- Qry
- Metrics
- Purple

**Forms Referenced:**
- Frm

## Procedures

### ChangeRubric_Click

**Type:** Private Sub  
**Lines:** 32  

**Calls:** ChangeRubric_Click, OpenRecordset

### UpdateScore

**Type:** Public Sub  
**Lines:** 25  

**Calls:** OpenRecordset, Fields, UpdateScore

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CloseFOrm_Click

### DisplayConfidentialityStatement_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** DisplayConfidentialityStatement_Click

### Form_Close

**Type:** Private Sub  
**Lines:** 6  

**Calls:** Form_Close, IsLoaded

### Form_Open

**Type:** Private Sub  
**Lines:** 41  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### Form_Timer

**Type:** Private Sub  
**Lines:** 6  

**Calls:** Form_Timer

### Submitpanel_Click

**Type:** Private Sub  
**Lines:** 87  

**Calls:** Column, Submitpanel_Click, OpenRecordset, Fields

