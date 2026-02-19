# Module: Form_People Disciplinary Information

**Type:** Form  
**Lines of Code:** 265  
**Source:** `ms_access_files\ruby\Forms\Frm People Disciplinary Information.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- People
- Temp

**Forms Referenced:**
- Frm

## Procedures

### AddGrievanceProcess_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** AddGrievanceProcess_Click

### AddHearingProcess_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** AddHearingProcess_Click

### AddInvestigationProcess_Click

**Type:** Private Sub  
**Lines:** 8  

**Calls:** AddInvestigationProcess_Click

### AddWarningLetter_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** AddWarningLetter_Click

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

### GrievanceProcessList_DblClick

**Type:** Private Sub  
**Lines:** 32  
**Parameters:** `Cancel As Integer`  

**Calls:** Fields, GrievanceProcessList_DblClick, OpenRecordset

### GrievanceProcessList_KeyDown

**Type:** Private Sub  
**Lines:** 14  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** GrievanceProcessList_KeyDown

### HearingProcessList_DblClick

**Type:** Private Sub  
**Lines:** 32  
**Parameters:** `Cancel As Integer`  

**Calls:** Fields, HearingProcessList_DblClick, OpenRecordset

### HearingProcessList_KeyDown

**Type:** Private Sub  
**Lines:** 14  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** HearingProcessList_KeyDown

### InvestigationProcessList_DblClick

**Type:** Private Sub  
**Lines:** 34  
**Parameters:** `Cancel As Integer`  

**Calls:** Fields, InvestigationProcessList_DblClick, OpenRecordset

### InvestigationProcessList_KeyDown

**Type:** Private Sub  
**Lines:** 15  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** InvestigationProcessList_KeyDown

### WarningLetterList_DblClick

**Type:** Private Sub  
**Lines:** 33  
**Parameters:** `Cancel As Integer`  

**Calls:** Fields, WarningLetterList_DblClick, OpenRecordset

### WarningLetterList_KeyDown

**Type:** Private Sub  
**Lines:** 14  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** WarningLetterList_KeyDown

