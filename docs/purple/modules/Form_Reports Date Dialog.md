# Module: Form_Reports Date Dialog

**Type:** Form  
**Lines of Code:** 60  
**Source:** `ms_access_files\purple\Forms\Frm Reports Date Dialog.txt`

## Dependencies


**Forms Referenced:**
- Frm

## Procedures

### OKButton_Click

**Type:** Private Sub  
**Lines:** 38  

**Calls:** ExportPercentDropoffAfterFristMeetingToExcel, OKButton_Click, ExportTerminationAnalysisDataToExcel, ExportAverageDaysPerStepToExcel

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (7 If statements)

### CancelButton_Click

**Type:** Private Sub  
**Lines:** 16  

**Calls:** IsLoaded, CancelButton_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

