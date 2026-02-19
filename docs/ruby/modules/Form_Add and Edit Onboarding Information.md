# Module: Form_Add and Edit Onboarding Information

**Type:** Form  
**Lines of Code:** 181  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit Onboarding Information.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- QryDef
- Actdatabase

**Tables Accessed:**
- On

**Forms Referenced:**
- Frm

## Procedures

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 31  

**Calls:** CloseForm_Click, IsLoaded

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (6 If statements)

### DistributeOnboardingForm_Click

**Type:** Private Sub  
**Lines:** 96  

**Calls:** QueryDefs, Fields, Eval, DistributeOnboardingForm_Click, OpenRecordset, SendOutlookMessage

**Complexity Notes:**
- ⚠️ High branching (21 If statements)

### ExitNoSave_Click

**Type:** Private Sub  
**Lines:** 22  

**Calls:** IsLoaded, ExitNoSave_Click

**Complexity Notes:**
- ⚠️ High branching (6 If statements)

### Form_Activate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** Form_Activate

### Form_BeforeUpdate

**Type:** Private Sub  
**Lines:** 4  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_BeforeUpdate

### Form_Close

**Type:** Private Sub  
**Lines:** 10  

**Calls:** Form_Close, IsLoaded

### Form_Open

**Type:** Private Sub  
**Lines:** 3  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

