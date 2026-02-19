# Module: basRelink

**Type:** Standard  
**Lines of Code:** 562  
**Source:** `ms_access_files\audit\Modules\basRelink.bas`

## Dependencies

**Module Dependencies:**
- db
- ws
- DBEngine
- fso

**Tables Accessed:**
- Access
- zstblODBC
- Else
- End
- SQL

## Procedures

### RelinkODBC

**Type:** Public Function  
**Lines:** 148  
**Returns:** Boolean  

**Calls:** RelinkODBC, DCount, Erl, TableDefs, OpenRecordset, CurrentDb

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (8 If statements)
- ⚠️ Large procedure (148 lines)

### Update_zstblODBC

**Type:** Public Function  
**Lines:** 70  
**Returns:** Boolean  

**Calls:** strSubArray, Update_zstblODBC, OpenRecordset, CurrentDb, strConnectArray

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### RelinkTablesLocal

**Type:** Public Function  
**Lines:** 75  
**Returns:** Boolean  

**Calls:** RelinkTablesLocal, CurrentDb, Workspaces, TableDefs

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

**Calls:** CurrentDb, TableExists, TableDefs

**Complexity Notes:**
- ⚠️ Uses On Error Resume Next

