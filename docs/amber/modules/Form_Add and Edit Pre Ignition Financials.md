# Module: Form_Add and Edit Pre Ignition Financials

**Type:** Form  
**Lines of Code:** 179  
**Source:** `ms_access_files\amber\Forms\Frm Add and Edit Pre Ignition Financials.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- Entrepreneur
- DoCmd

**Forms Referenced:**
- Frm

## Procedures

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CloseForm_Click

### CloseFormAndSave_Click

**Type:** Private Sub  
**Lines:** 106  

**Calls:** CloseFormAndSave_Click, Fields, WHERE, WriteFinancialHistoryRecord, OpenRecordset

**Complexity Notes:**
- ⚠️ High branching (13 If statements)
- ⚠️ Large procedure (106 lines)

### Form_Close

**Type:** Private Sub  
**Lines:** 5  

**Calls:** IsLoaded, Form_Close

### Form_Open

**Type:** Private Sub  
**Lines:** 56  
**Parameters:** `Cancel As Integer`  

**Calls:** Fields, Year, Column, Form_Open, OpenRecordset

