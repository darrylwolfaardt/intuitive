# Module: Mod Utilities

**Type:** Standard  
**Lines of Code:** 158  
**Source:** `ms_access_files\gateway\Modules\Mod Utilities.bas`

## Dependencies


## Procedures

### GetXofY

**Type:** Public Function  
**Lines:** 16  
**Parameters:** `f As Form`  

**Calls:** GetXofY

**Complexity Notes:**
- ⚠️ Uses On Error Resume Next

### IsLoaded

**Type:** Public Function  
**Lines:** 13  
**Parameters:** `ByVal strFormName As String`  
**Returns:** Boolean  

**Calls:** SysCmd, Forms, IsLoaded

### StringsSameCase

**Type:** Public Function  
**Lines:** 9  
**Parameters:** `X As String, Y As String`  
**Returns:** Boolean  

**Calls:** StringsSameCase

### CheckForUpper

**Type:** Public Function  
**Lines:** 13  
**Parameters:** `CheckString As String`  

**Calls:** CheckForUpper, Asc

### CheckForSpecial

**Type:** Public Function  
**Lines:** 20  
**Parameters:** `CheckString As String`  

**Calls:** CheckForSpecial, Asc

### CheckForNumber

**Type:** Public Function  
**Lines:** 13  
**Parameters:** `CheckString As String`  

**Calls:** CheckForNumber, Asc

### CalcWorkdays

**Type:** Public Function  
**Lines:** 32  
**Parameters:** `StartDate, EndDate`  
**Returns:** Integer  

**Calls:** DateDiff, CalcWorkdays

**Complexity Notes:**
- ⚠️ Contains GoTo statements

### ObjectCounts

**Type:** Public Sub  
**Lines:** 18  

**Calls:** ObjectCounts

