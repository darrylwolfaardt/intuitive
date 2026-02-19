# Module: Form_Remove Duplicates

**Type:** Form  
**Lines of Code:** 40  
**Source:** `ms_access_files\ruby\Forms\Frm Remove Duplicates.txt`

## Dependencies

**Module Dependencies:**
- conndb

**Tables Accessed:**
- existing

## Procedures

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 13  

**Calls:** CloseForm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### MergeDuplicates_Click

**Type:** Private Sub  
**Lines:** 20  

**Calls:** TableDefs, CreateQueryDef, MergeDuplicates_Click

