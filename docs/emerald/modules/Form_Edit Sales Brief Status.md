# Module: Form_Edit Sales Brief Status

**Type:** Form  
**Lines of Code:** 192  
**Source:** `ms_access_files\emerald\Forms\Frm Edit Sales Brief Status.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- RecSet

**Tables Accessed:**
- RecSet
- Email
- Sales
- Principals

**Forms Referenced:**
- Frm

## Procedures

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 91  

**Calls:** Asc, CloseFOrm_Click, SendOutlookMessage, Fields, Year, IIf, Month, Day, Column, OpenRecordset

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (6 If statements)

### Form_Open

**Type:** Private Sub  
**Lines:** 7  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### Sales_Brief_Status_ID_AfterUpdate

**Type:** Private Sub  
**Lines:** 83  

**Calls:** WHERE, Fields, OpenRecordset, Sales_Brief_Status_ID_AfterUpdate

**Complexity Notes:**
- ⚠️ High branching (13 If statements)

