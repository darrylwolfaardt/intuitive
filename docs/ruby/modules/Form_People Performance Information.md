# Module: Form_People Performance Information

**Type:** Form  
**Lines of Code:** 549  
**Source:** `ms_access_files\ruby\Forms\Frm People Performance Information.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase
- QuesRecSet

**Tables Accessed:**
- People
- RecSet
- QuesRecSet

**Forms Referenced:**
- Frm

## Procedures

### AddAwardRecognition_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** AddAwardRecognition_Click

### AddCareRecord_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** AddCareRecord_Click

### AddCheckinMeeting_Click

**Type:** Private Sub  
**Lines:** 23  

**Calls:** AddCheckinMeeting_Click, Fields, OpenRecordset

### AddMeGRAPHScores_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** AddMeGRAPHScores_Click

### AddPerformanceReviewMeeting_Click

**Type:** Private Sub  
**Lines:** 46  

**Calls:** Fields, AddPerformanceReviewMeeting_Click, OpenRecordset

### AddProbationReview_Click

**Type:** Private Sub  
**Lines:** 85  

**Calls:** Fields, AddProbationReview_Click, OpenRecordset

### AddThreePlusOneReview_Click

**Type:** Private Sub  
**Lines:** 6  

**Calls:** AddThreePlusOneReview_Click

### AwardRecognitionList_DblClick

**Type:** Private Sub  
**Lines:** 35  
**Parameters:** `Cancel As Integer`  

**Calls:** Fields, AwardRecognitionList_DblClick, OpenRecordset

### AwardRecognitionList_KeyDown

**Type:** Private Sub  
**Lines:** 12  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** AwardRecognitionList_KeyDown

### CareRecordList_DblClick

**Type:** Private Sub  
**Lines:** 35  
**Parameters:** `Cancel As Integer`  

**Calls:** Fields, CareRecordList_DblClick, OpenRecordset

### CareRecordList_KeyDown

**Type:** Private Sub  
**Lines:** 12  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** CareRecordList_KeyDown

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 31  

**Calls:** CloseForm_Click, IsLoaded

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (6 If statements)

### Form_Activate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** Form_Activate

### Form_Open

**Type:** Private Sub  
**Lines:** 3  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### MeGRAPHList_DblClick

**Type:** Private Sub  
**Lines:** 36  
**Parameters:** `Cancel As Integer`  

**Calls:** Fields, MeGRAPHList_DblClick, OpenRecordset

### MeGRAPHList_KeyDown

**Type:** Private Sub  
**Lines:** 12  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** MeGRAPHList_KeyDown

### PerformanceReviewList_DblClick

**Type:** Private Sub  
**Lines:** 142  
**Parameters:** `Cancel As Integer`  

**Calls:** Fields, PerformanceReviewList_DblClick, OpenRecordset, Column

**Complexity Notes:**
- ⚠️ High branching (14 If statements)
- ⚠️ Large procedure (142 lines)

### ProbationReviewList_DblClick

**Type:** Private Sub  
**Lines:** 9  
**Parameters:** `Cancel As Integer`  

**Calls:** ProbationReviewList_DblClick, Column

### ProbationReviewList_KeyDown

**Type:** Private Sub  
**Lines:** 17  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** ProbationReviewList_KeyDown, Column

### ThreePlusOneReviewList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** ThreePlusOneReviewList_DblClick

