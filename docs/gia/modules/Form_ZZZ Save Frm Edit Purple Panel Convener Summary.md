# Module: Form_ZZZ Save Frm Edit Purple Panel Convener Summary

**Type:** Form  
**Lines of Code:** 179  
**Source:** `ms_access_files\gia\Forms\ZZZ Save Frm Edit Purple Panel Convener Summary.txt`

## Dependencies

**Module Dependencies:**
- AllRecSet
- ActDatabase
- RecSet
- HistRecSet
- CompRecSet

**Tables Accessed:**
- Entrepreneur
- the
- AllRecSet
- Entrepreneurs
- RecSet
- HistRecSet
- If

**Forms Referenced:**
- Frm

## Procedures

### AdjustScore_Click

**Type:** Private Sub  
**Lines:** 6  

**Calls:** AdjustScore_Click

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CloseFOrm_Click

### Form_Close

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Form_Close, IsLoaded

### Form_Open

**Type:** Private Sub  
**Lines:** 15  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### SelectPanelist_AfterUpdate

**Type:** Private Sub  
**Lines:** 13  

**Calls:** SelectPanelist_AfterUpdate

### SubmitFinalPanel_Click

**Type:** Private Sub  
**Lines:** 126  

**Calls:** Column, Fields, OpenRecordset, SubmitFinalPanel_Click

**Complexity Notes:**
- ⚠️ High branching (11 If statements)
- ⚠️ Large procedure (126 lines)

