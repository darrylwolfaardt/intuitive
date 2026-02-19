# Module: basRelink

**Type:** Standard  
**Lines of Code:** 562  
**Source:** `ms_access_files\emerald\Modules\basRelink.bas`

## Dependencies

**Module Dependencies:**
- DBEngine
- fso
- ws
- db

**Tables Accessed:**
- Else
- SQL
- End
- Access
- zstblODBC

## Procedures

### RelinkODBC

**Type:** Public Function  
**Lines:** 148  
**Returns:** Boolean  

**Calls:** TableDefs, DCount, CurrentDb, RelinkODBC, Erl, OpenRecordset

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (8 If statements)
- ⚠️ Large procedure (148 lines)

### Update_zstblODBC

**Type:** Public Function  
**Lines:** 70  
**Returns:** Boolean  

**Calls:** Update_zstblODBC, CurrentDb, strConnectArray, strSubArray, OpenRecordset

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### RelinkTablesLocal

**Type:** Public Function  
**Lines:** 75  
**Returns:** Boolean  

**Calls:** Workspaces, CurrentDb, TableDefs, RelinkTablesLocal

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

