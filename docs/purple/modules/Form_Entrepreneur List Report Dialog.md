# Module: Form_Entrepreneur List Report Dialog

**Type:** Form  
**Lines of Code:** 1013  
**Source:** `ms_access_files\purple\Forms\Frm Entrepreneur List Report Dialog.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- Qry

**Forms Referenced:**
- Frm

**External References:**
- Excel.Application

## Procedures

### ExportEntrepreneurList

**Type:** Public Sub  
**Lines:** 124  
**Parameters:** `TheWhereStr As String`  

**Calls:** ExportEntrepreneurList, Columns, Cells, OpenRecordset, Fields, Worksheets, CreateObject

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ Large procedure (124 lines)

### ExportEntrepreneurPipelineList

**Type:** Public Sub  
**Lines:** 124  
**Parameters:** `TheWhereStr As String`  

**Calls:** Columns, Cells, OpenRecordset, ExportEntrepreneurPipelineList, Fields, Worksheets, CreateObject

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ Large procedure (124 lines)

### ExportEntrepreneurIgnitionList

**Type:** Public Sub  
**Lines:** 131  
**Parameters:** `TheWhereStr As String`  

**Calls:** Columns, Cells, OpenRecordset, ExportEntrepreneurIgnitionList, Fields, Worksheets, CreateObject

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ Large procedure (131 lines)

### ExportEntrepreneurRaizcorpossiblesList

**Type:** Public Sub  
**Lines:** 102  
**Parameters:** `TheWhereStr As String`  

**Calls:** Columns, Cells, OpenRecordset, Fields, Worksheets, CreateObject, ExportEntrepreneurRaizcorpossiblesList

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ Large procedure (102 lines)

### ExportEntrepreneurActiveList

**Type:** Public Sub  
**Lines:** 134  
**Parameters:** `TheWhereStr As String`  

**Calls:** Columns, Cells, OpenRecordset, Fields, Worksheets, ExportEntrepreneurActiveList, CreateObject

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ Large procedure (134 lines)

### ExportEntrepreneurPartSponsorshipList

**Type:** Public Sub  
**Lines:** 104  
**Parameters:** `TheWhereStr As String`  

**Calls:** ExportEntrepreneurPartSponsorshipList, Columns, Cells, OpenRecordset, Fields, Worksheets, CreateObject

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ Large procedure (104 lines)

### ExportEntrepreneurGraduatingList

**Type:** Public Sub  
**Lines:** 97  
**Parameters:** `TheWhereStr As String`  

**Calls:** Columns, Cells, OpenRecordset, ExportEntrepreneurGraduatingList, Fields, Worksheets, CreateObject

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### ExportEntrepreneurPurpleMeetingList

**Type:** Public Sub  
**Lines:** 89  

**Calls:** Columns, Cells, OpenRecordset, Fields, Worksheets, ExportEntrepreneurPurpleMeetingList, CreateObject

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### OKButton_Click

**Type:** Private Sub  
**Lines:** 77  

**Calls:** ExportEntrepreneurList, ExportEntrepreneurPartSponsorshipList, OKButton_Click, ExportEntrepreneurPipelineList, ExportEntrepreneurIgnitionList, ExportEntrepreneurGraduatingList, ExportEntrepreneurActiveList, ExportEntrepreneurRaizcorpossiblesList

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (21 If statements)

### CancelButton_Click

**Type:** Private Sub  
**Lines:** 16  

**Calls:** IsLoaded, CancelButton_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements

