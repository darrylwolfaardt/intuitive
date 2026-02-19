# Module: Form_Backdoor Frm Add and Edit Pre Ignition Financials

**Type:** Form  
**Lines of Code:** 124  
**Source:** `ms_access_files\amber\Forms\Backdoor Frm Add and Edit Pre Ignition Financials.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- DoCmd

**Forms Referenced:**
- Backdoor

## Procedures

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** CloseForm_Click

### CloseFormAndSave_Click

**Type:** Private Sub  
**Lines:** 60  

**Calls:** FindFirst, CloseFormAndSave_Click, OpenRecordset, Fields

### Form_Close

**Type:** Private Sub  
**Lines:** 5  

**Calls:** IsLoaded, Form_Close

### Form_Open

**Type:** Private Sub  
**Lines:** 47  
**Parameters:** `Cancel As Integer`  

**Calls:** Fields, Year, Column, Form_Open, OpenRecordset

