# Module: Form_Workshop Attendance Register Report Dialog

**Type:** Form  
**Lines of Code:** 50  
**Source:** `ms_access_files\purple\Forms\Frm Workshop Attendance Register Report Dialog.txt`

## Dependencies


**Forms Referenced:**
- Frm

## Procedures

### Form_Close

**Type:** Private Sub  
**Lines:** 7  

**Calls:** IsLoaded, Form_Close

### OKButton_Click

**Type:** Private Sub  
**Lines:** 22  

**Calls:** OKButton_Click, ExportWorkshopAttendanceRegisterToExcel

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### CancelButton_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CancelButton_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

