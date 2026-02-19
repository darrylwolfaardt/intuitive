# Module: Form_Edit Purple Panel Convener Summary

**Type:** Form  
**Lines of Code:** 469  
**Source:** `ms_access_files\gia\Forms\Frm Edit Purple Panel Convener Summary.txt`

## Dependencies

**Module Dependencies:**
- AllRecSet
- ActDatabase
- RecSet
- StgRecSet
- HistRecSet
- QryDef
- CompRecSet
- PPRecSet
- PanRecSet

**Tables Accessed:**
- Entrepreneur
- the
- AllRecSet
- Entrepreneurs
- Temp
- RecSet
- End
- HistRecSet
- Qry
- If
- Purple
- StrCriteria

**Forms Referenced:**
- Frm

**External References:**
- Word.Application
- kernel32.dll

## Procedures

### GenerateTheReport

**Type:** Public Sub  
**Lines:** 103  

**Calls:** Column, GenerateTheReport, OpenRecordset, QueryDefs, Fields, Eval

**Complexity Notes:**
- ⚠️ Large procedure (103 lines)

### AdjustScore_Click

**Type:** Private Sub  
**Lines:** 6  

**Calls:** AdjustScore_Click

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CloseFOrm_Click

### CopyStrengthsDevAreas_Click

**Type:** Private Sub  
**Lines:** 82  

**Calls:** CopyStrengthsDevAreas_Click, OpenRecordset, Chr, CreateObject, Fields

### Form_Close

**Type:** Private Sub  
**Lines:** 6  

**Calls:** Form_Close, IsLoaded

### Form_Open

**Type:** Private Sub  
**Lines:** 14  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### Panelist1_Click

**Type:** Private Sub  
**Lines:** 6  

**Calls:** Panelist1_Click, IsLoaded

### Panelist2_Click

**Type:** Private Sub  
**Lines:** 6  

**Calls:** Panelist2_Click, IsLoaded

### Panelist3_Click

**Type:** Private Sub  
**Lines:** 6  

**Calls:** Panelist3_Click, IsLoaded

### SubmitFinalPanel_Click

**Type:** Private Sub  
**Lines:** 210  

**Calls:** Column, Fields, OpenRecordset, SubmitFinalPanel_Click

**Complexity Notes:**
- ⚠️ High branching (21 If statements)
- ⚠️ Large procedure (210 lines)

### Suitabe_for_Recommended_Programme_AfterUpdate

**Type:** Private Sub  
**Lines:** 9  

**Calls:** Suitabe_for_Recommended_Programme_AfterUpdate

