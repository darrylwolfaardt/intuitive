# Module: Form_SubFrm Edit Company Principal Project

**Type:** Form  
**Lines of Code:** 297  
**Source:** `ms_access_files\garnet\Forms\SubFrm Edit Company Principal Project.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- RecSet2
- RecSet

**Tables Accessed:**
- Principal
- Qry
- RecSet
- Entrepreneur
- End

**Forms Referenced:**
- Frm

## Procedures

### Allocated_Amount_AfterUpdate

**Type:** Private Sub  
**Lines:** 62  

**Calls:** Fields, OpenRecordset, Column, Allocated_Amount_AfterUpdate

**Complexity Notes:**
- ⚠️ High branching (6 If statements)

### DeletePrincipalProject_Click

**Type:** Private Sub  
**Lines:** 58  

**Calls:** Fields, OpenRecordset, DeletePrincipalProject_Click

**Complexity Notes:**
- ⚠️ High branching (9 If statements)

### Form_Current

**Type:** Private Sub  
**Lines:** 17  

**Calls:** Form_Current

### Lump_Sum_Allocation_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Lump_Sum_Allocation_AfterUpdate

### Monthly_Allocated_Amount_AfterUpdate

**Type:** Private Sub  
**Lines:** 22  

**Calls:** Fields, OpenRecordset, Monthly_Allocated_Amount_AfterUpdate

### NextRecord_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** NextRecord_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### PrevRecord_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** PrevRecord_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### Replacement_Status_AfterUpdate

**Type:** Private Sub  
**Lines:** 38  

**Calls:** Fields, OpenRecordset, Column, Replacement_Status_AfterUpdate

### Replacement_Status_BeforeUpdate

**Type:** Private Sub  
**Lines:** 6  
**Parameters:** `Cancel As Integer`  

**Calls:** Replacement_Status_BeforeUpdate, SendKeys

**Complexity Notes:**
- ⚠️ Uses SendKeys

### Selection_Fee_AfterUpdate

**Type:** Private Sub  
**Lines:** 22  

**Calls:** Fields, Selection_Fee_AfterUpdate, OpenRecordset

### Selection_Fee_Type_AfterUpdate

**Type:** Private Sub  
**Lines:** 19  

**Calls:** Fields, Selection_Fee_Type_AfterUpdate, OpenRecordset

