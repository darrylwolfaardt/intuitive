# Module: basRelink

**Type:** Standard  
**Lines of Code:** 562  
**Source:** `ms_access_files\gateway\Modules\basRelink.bas`

## Dependencies

**Module Dependencies:**
- DBEngine
- db
- ws
- fso

**Tables Accessed:**
- zstblODBC
- End
- Access
- SQL
- Else

## Procedures

### RelinkODBC

**Type:** Public Function  
**Lines:** 148  
**Returns:** Boolean  

**Calls:** OpenRecordset, DCount, Erl, TableDefs, RelinkODBC, CurrentDb

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (8 If statements)
- ⚠️ Large procedure (148 lines)

### Update_zstblODBC

**Type:** Public Function  
**Lines:** 70  
**Returns:** Boolean  

**Calls:** strConnectArray, OpenRecordset, Update_zstblODBC, strSubArray, CurrentDb

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### RelinkTablesLocal

**Type:** Public Function  
**Lines:** 75  
**Returns:** Boolean  

**Calls:** RelinkTablesLocal, Workspaces, TableDefs, CurrentDb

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

**Calls:** TableDefs, TableExists, CurrentDb

**Complexity Notes:**
- ⚠️ Uses On Error Resume Next

