# Module: basRelink

**Type:** Standard  
**Lines of Code:** 604  
**Source:** `ms_access_files\purple\Modules\basRelink.bas`

## Dependencies

**Module Dependencies:**
- ws
- DBEngine
- db
- fso

**Tables Accessed:**
- zstblODBC_tables
- zstblODBC
- SQL
- Access
- End
- Else
- Next

## Procedures

### RelinkODBC

**Type:** Public Function  
**Lines:** 153  
**Returns:** Boolean  

**Calls:** DCount, OpenRecordset, CurrentDb, Erl, RelinkODBC, TableDefs

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (7 If statements)
- ⚠️ Large procedure (153 lines)

### Update_zstblODBC

**Type:** Public Function  
**Lines:** 70  
**Returns:** Boolean  

**Calls:** OpenRecordset, CurrentDb, strConnectArray, Update_zstblODBC, strSubArray

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### CompactTablesMain

**Type:** Public Function  
**Lines:** 19  
**Returns:** Boolean  

**Calls:** CompactTablesMain

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### TableExists

**Type:** Public Function  
**Lines:** 20  
**Parameters:** `ByVal pstrTableName As String`  
**Returns:** Boolean  

**Calls:** TableExists, TableDefs, CurrentDb

**Complexity Notes:**
- ⚠️ Uses On Error Resume Next

### PopulateTableList

**Type:** Public Sub  
**Lines:** 36  

**Calls:** PopulateTableList, Fields

**Complexity Notes:**
- ⚠️ Contains GoTo statements

