# Module: basRelink

**Type:** Standard  
**Lines of Code:** 562  
**Source:** `ms_access_files\gia\Modules\basRelink.bas`

## Dependencies

**Module Dependencies:**
- DBEngine
- db
- ws
- fso

**Tables Accessed:**
- Access
- End
- Else
- zstblODBC
- SQL

## Procedures

### RelinkODBC

**Type:** Public Function  
**Lines:** 148  
**Returns:** Boolean  

**Calls:** DCount, OpenRecordset, CurrentDb, TableDefs, RelinkODBC, Erl

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (8 If statements)
- ⚠️ Large procedure (148 lines)

### Update_zstblODBC

**Type:** Public Function  
**Lines:** 70  
**Returns:** Boolean  

**Calls:** strSubArray, OpenRecordset, CurrentDb, Update_zstblODBC, strConnectArray

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### RelinkTablesLocal

**Type:** Public Function  
**Lines:** 75  
**Returns:** Boolean  

**Calls:** TableDefs, Workspaces, CurrentDb, RelinkTablesLocal

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### CompactTablesMain

**Type:** Public Function  
**Lines:** 19  
**Returns:** Boolean  

**Calls:** CompactTablesMain

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### CompactTablesLocal

**Type:** Public Function  
**Lines:** 56  
**Returns:** Boolean  

**Calls:** Workspaces, CompactTablesLocal

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### TableExists

**Type:** Public Function  
**Lines:** 20  
**Parameters:** `ByVal pstrTableName As String`  
**Returns:** Boolean  

**Calls:** TableDefs, CurrentDb, TableExists

**Complexity Notes:**
- ⚠️ Uses On Error Resume Next

