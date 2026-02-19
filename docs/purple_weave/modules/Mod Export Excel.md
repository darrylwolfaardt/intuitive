# Module: Mod Export Excel

**Type:** Standard  
**Lines of Code:** 261  
**Source:** `ms_access_files\purple_weave\Modules\Mod Export Excel.bas`

## Dependencies

**Module Dependencies:**
- Actdatabase
- RecSet

**Tables Accessed:**
- the

**External References:**
- Excel.Application

## Procedures

### ExportActionLogToExcel

**Type:** Public Sub  
**Lines:** 259  
**Parameters:** `FromAuto As Boolean, Optional TheFileName As String`  

**Calls:** Worksheets, Approval, Workbooks, Cells, CreateObject, OpenRecordset, Columns, Fields, ExportActionLogToExcel

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (13 If statements)
- ⚠️ Large procedure (259 lines)

