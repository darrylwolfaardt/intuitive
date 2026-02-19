# Module: Form_Reports Month Year Dialog

**Type:** Form  
**Lines of Code:** 70  
**Source:** `ms_access_files\amber\Forms\Frm Reports Month Year Dialog.txt`

## Dependencies


**Forms Referenced:**
- Frm

## Procedures

### OKButton_Click

**Type:** Private Sub  
**Lines:** 36  

**Calls:** OKButton_Click, ExportPrincipalSpendByPrincipalCompanyOneMonthToExcel, ExportBookkeeperTrackerToExcel, ExportSDMOpalShiftReportToExcel

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (7 If statements)

### CancelButton_Click

**Type:** Private Sub  
**Lines:** 16  

**Calls:** CancelButton_Click, IsLoaded

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### Submission_Month_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Submission_Month_AfterUpdate, MonthName, Column

