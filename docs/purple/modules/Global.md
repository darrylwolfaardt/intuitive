# Module: Global

**Type:** Standard  
**Lines of Code:** 100  
**Source:** `ms_access_files\purple\Modules\Global.bas`

## Dependencies

**Module Dependencies:**
- Actdatabase

**Tables Accessed:**
- Qry
- TempLeadsReport

## Procedures

### DigiReport

**Type:** Public Function  
**Lines:** 39  
**Parameters:** `Optional DteFrm As Date, Optional DteTo As Date`  

**Calls:** TempLeadsReport, Year, Month, DigiReport, DateAdd, Int, FROM, DateSerial

### SQLRun

**Type:** Public Function  
**Lines:** 29  
**Parameters:** `SQLString As String, Optional IgnoreError As Boolean = False, Optional IsQuery As Boolean = False`  
**Returns:** Boolean  

**Calls:** SQLRun

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### CleanTbl

**Type:** Public Function  
**Lines:** 11  
**Parameters:** `sTblNme As String, Optional sWhere As String = ""`  
**Returns:** Boolean  

**Calls:** IsTable, WHERE, CleanTbl

### IsTable

**Type:** Public Function  
**Lines:** 16  
**Parameters:** `sTablenme As String`  
**Returns:** Boolean  

**Calls:** IsTable

