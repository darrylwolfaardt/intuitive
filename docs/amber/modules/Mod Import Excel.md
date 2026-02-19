# Module: Mod Import Excel

**Type:** Standard  
**Lines of Code:** 183  
**Source:** `ms_access_files\amber\Modules\Mod Import Excel.bas`

## Dependencies

**Module Dependencies:**
- Actdatabase
- Workbooks
- MonthRecSet
- EmpRecSet
- PreRecSet
- TempRecSet
- RecSet

**Tables Accessed:**
- End
- Else
- Qry

**External References:**
- Excel.Application

## Procedures

### ImportFinancials

**Type:** Public Sub  
**Lines:** 181  
**Parameters:** `FromAuto As Boolean`  

**Calls:** Day, IIf, Fields, Dir, Year, Workbooks, Cells, DateSerial, ImportFinancials, Chr (+6 more)

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (13 If statements)
- ⚠️ Large procedure (181 lines)

