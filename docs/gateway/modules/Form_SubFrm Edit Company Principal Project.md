# Module: Form_SubFrm Edit Company Principal Project

**Type:** Form  
**Lines of Code:** 246  
**Source:** `ms_access_files\gateway\Forms\SubFrm Edit Company Principal Project.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- RecSet

**Tables Accessed:**
- Entrepreneur
- RecSet
- End
- Qry

**Forms Referenced:**
- Frm

## Procedures

### Allocated_Amount_AfterUpdate

**Type:** Private Sub  
**Lines:** 49  

**Calls:** OpenRecordset, Column, Fields, Allocated_Amount_AfterUpdate

### DeletePrincipalProject_Click

**Type:** Private Sub  
**Lines:** 11  

**Calls:** DeletePrincipalProject_Click

### Form_Current

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Form_Current

### Lump_Sum_Allocation_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Lump_Sum_Allocation_AfterUpdate

### Monthly_Allocated_Amount_AfterUpdate

**Type:** Private Sub  
**Lines:** 22  

**Calls:** OpenRecordset, Fields, Monthly_Allocated_Amount_AfterUpdate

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

### Principal_Project_Pillar_ID_AfterUpdate

**Type:** Private Sub  
**Lines:** 19  

**Calls:** Principal_Project_Pillar_ID_AfterUpdate, OpenRecordset, Column, Fields

### Replacement_Status_AfterUpdate

**Type:** Private Sub  
**Lines:** 36  

**Calls:** Replacement_Status_AfterUpdate, OpenRecordset, Column, Fields

### Replacement_Status_BeforeUpdate

**Type:** Private Sub  
**Lines:** 6  
**Parameters:** `Cancel As Integer`  

**Calls:** SendKeys, Replacement_Status_BeforeUpdate

**Complexity Notes:**
- ⚠️ Uses SendKeys

### Selection_Fee_AfterUpdate

**Type:** Private Sub  
**Lines:** 19  

**Calls:** Selection_Fee_AfterUpdate, OpenRecordset, Fields

### Selection_Fee_Type_AfterUpdate

**Type:** Private Sub  
**Lines:** 19  

**Calls:** Selection_Fee_Type_AfterUpdate, OpenRecordset, Fields

