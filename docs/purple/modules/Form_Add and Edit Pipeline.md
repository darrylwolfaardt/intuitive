# Module: Form_Add and Edit Pipeline

**Type:** Form  
**Lines of Code:** 160  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Pipeline.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- Product
- RecSet
- Pipelines
- Products
- Qry
- End

**Forms Referenced:**
- Frm

## Procedures

### AddToPipeline_Click

**Type:** Private Sub  
**Lines:** 18  

**Calls:** OpenRecordset, Fields, AddToPipeline_Click

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 30  

**Calls:** CloseFOrm_Click, Column

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### CopyPipeline_Click

**Type:** Private Sub  
**Lines:** 9  

**Calls:** CopyPipeline_Click

### DeletePipeline_Click

**Type:** Private Sub  
**Lines:** 33  

**Calls:** DeletePipeline_Click, OpenRecordset

### Form_Close

**Type:** Private Sub  
**Lines:** 5  

**Calls:** IsLoaded, Form_Close

### Form_Open

**Type:** Private Sub  
**Lines:** 10  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open, Column

### InPipelineList_KeyDown

**Type:** Private Sub  
**Lines:** 11  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** InPipelineList_KeyDown

### PrintPipeline_Click

**Type:** Private Sub  
**Lines:** 8  

**Calls:** PrintPipeline_Click

### The_Pipeline_ID_AfterUpdate

**Type:** Private Sub  
**Lines:** 20  

**Calls:** The_Pipeline_ID_AfterUpdate

