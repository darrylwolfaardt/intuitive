# Module: Form_Rubric List

**Type:** Form  
**Lines of Code:** 114  
**Source:** `ms_access_files\gia\Forms\Frm Rubric List.txt`

## Dependencies

**Module Dependencies:**
- ActDatabase

**Tables Accessed:**
- the
- Rubrics
- Temp
- Rubric
- Qry
- Purple

## Procedures

### AddRubric_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** AddRubric_Click

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### EditMetrics_Click

**Type:** Private Sub  
**Lines:** 12  

**Calls:** EditMetrics_Click

### MetricList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** MetricList_DblClick

### MetricList_KeyDown

**Type:** Private Sub  
**Lines:** 29  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** MetricList_KeyDown, WHERE, OpenRecordset

### RubricList_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** RubricList_AfterUpdate

### RubricList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** RubricList_DblClick

### RubricList_KeyDown

**Type:** Private Sub  
**Lines:** 31  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** RubricList_KeyDown, OpenRecordset, WHERE

