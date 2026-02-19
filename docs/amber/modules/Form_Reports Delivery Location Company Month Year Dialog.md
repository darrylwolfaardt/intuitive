# Module: Form_Reports Delivery Location Company Month Year Dialog

**Type:** Form  
**Lines of Code:** 111  
**Source:** `ms_access_files\amber\Forms\Frm Reports Delivery Location Company Month Year Dialog.txt`

## Dependencies


**Tables Accessed:**
- Temp

**Forms Referenced:**
- Frm

## Procedures

### PopulateTempComplianceByCompany

**Type:** Public Sub  
**Lines:** 8  

**Calls:** PopulateTempComplianceByCompany

### OKButton_Click

**Type:** Private Sub  
**Lines:** 52  

**Calls:** ExportBookingComplianceByCompanyToExcel, OKButton_Click, ExportBookingComplianceByDeliveryLocationToExcel, ExportPrincipalSpendByCompanyToExcel, ExportPrincipalSpendByDeliveryLocationToExcel

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (14 If statements)

### CancelButton_Click

**Type:** Private Sub  
**Lines:** 16  

**Calls:** CancelButton_Click, IsLoaded

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### ReportType_AfterUpdate

**Type:** Private Sub  
**Lines:** 13  

**Calls:** ReportType_AfterUpdate

### Submission_Month_AfterUpdate

**Type:** Private Sub  
**Lines:** 6  

**Calls:** Submission_Month_AfterUpdate, DateSerial, Column, DateAdd

### Submission_Year_AfterUpdate

**Type:** Private Sub  
**Lines:** 6  

**Calls:** DateSerial, Column, Submission_Year_AfterUpdate, DateAdd

