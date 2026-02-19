# Module: Form_Company Add Allocation List

**Type:** Form  
**Lines of Code:** 195  
**Source:** `ms_access_files\garnet\Forms\Frm Company Add Allocation List.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- AllRecSet
- RecSet

**Tables Accessed:**
- Entrepreneur
- RecSet
- End
- Qry

**Forms Referenced:**
- Frm

## Procedures

### CalculatePartialMonthlyBillingAmount

**Type:** Public Sub  
**Lines:** 8  

**Calls:** DateDiff, CalculatePartialMonthlyBillingAmount

### Allocated_Amount_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Column, Allocated_Amount_AfterUpdate

### AllocateFrom_AfterUpdate

**Type:** Private Sub  
**Lines:** 18  

**Calls:** AllocateFrom_AfterUpdate

### ClearFilters_Click

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WHERE, ClearFilters_Click

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### Form_Close

**Type:** Private Sub  
**Lines:** 14  

**Calls:** IsLoaded, Form_Close

### Form_Open

**Type:** Private Sub  
**Lines:** 9  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### ReplacementList_AfterUpdate

**Type:** Private Sub  
**Lines:** 12  

**Calls:** Column, ReplacementList_AfterUpdate

### StrCriteria1_AfterUpdate

**Type:** Private Sub  
**Lines:** 17  

**Calls:** WHERE, StrCriteria1_AfterUpdate, Chr

### UseThisPrincipalProject_Click

**Type:** Private Sub  
**Lines:** 74  

**Calls:** Fields, OpenRecordset, Column, UseThisPrincipalProject_Click

