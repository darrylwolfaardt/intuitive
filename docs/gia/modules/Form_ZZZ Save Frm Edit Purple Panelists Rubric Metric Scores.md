# Module: Form_ZZZ Save Frm Edit Purple Panelists Rubric Metric Scores

**Type:** Form  
**Lines of Code:** 179  
**Source:** `ms_access_files\gia\Forms\ZZZ Save Frm Edit Purple Panelists Rubric Metric Scores.txt`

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
- Purple

**Forms Referenced:**
- Frm

## Procedures

### UpdateScore

**Type:** Public Sub  
**Lines:** 25  

**Calls:** OpenRecordset, Fields, UpdateScore

### ChangeRubric_Click

**Type:** Private Sub  
**Lines:** 5  

**Calls:** ChangeRubric_Click

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CloseFOrm_Click

### Form_Close

**Type:** Private Sub  
**Lines:** 6  

**Calls:** Form_Close, IsLoaded

### Form_Open

**Type:** Private Sub  
**Lines:** 36  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### Form_Timer

**Type:** Private Sub  
**Lines:** 6  

**Calls:** Form_Timer

### Submitpanel_Click

**Type:** Private Sub  
**Lines:** 86  

**Calls:** Column, Submitpanel_Click, OpenRecordset, Fields

