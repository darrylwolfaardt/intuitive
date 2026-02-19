# Module: Form_Reports Date Dialog

**Type:** Form  
**Lines of Code:** 85  
**Source:** `ms_access_files\amber\Forms\Frm Reports Date Dialog.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase
- MonRecSet

**Tables Accessed:**
- TheDate
- Temp

**Forms Referenced:**
- Frm

## Procedures

### PopulateMonthYearTable

**Type:** Public Sub  
**Lines:** 35  

**Calls:** PopulateMonthYearTable, Fields, Year, Month, DateAdd, OpenRecordset

### OKButton_Click

**Type:** Private Sub  
**Lines:** 26  

**Calls:** OKButton_Click, ExportFinanceDetailToExcel

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### CancelButton_Click

**Type:** Private Sub  
**Lines:** 16  

**Calls:** CancelButton_Click, IsLoaded

**Complexity Notes:**
- ⚠️ Contains GoTo statements

