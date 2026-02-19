# Module: Form_SubFrm Sales Brief Principal Contacts

**Type:** Form  
**Lines of Code:** 136  
**Source:** `ms_access_files\emerald\Forms\SubFrm Sales Brief Principal Contacts.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- RecSet

**Tables Accessed:**
- Sales
- Principals

**Forms Referenced:**
- Frm

## Procedures

### Contact_Email_AfterUpdate

**Type:** Private Sub  
**Lines:** 7  

**Calls:** WriteRevisionHistoryRecord, Contact_Email_AfterUpdate, IsLoaded

### Contact_First_Name_AfterUpdate

**Type:** Private Sub  
**Lines:** 7  

**Calls:** WriteRevisionHistoryRecord, Contact_First_Name_AfterUpdate, IsLoaded

### Contact_Phone_AfterUpdate

**Type:** Private Sub  
**Lines:** 7  

**Calls:** WriteRevisionHistoryRecord, Contact_Phone_AfterUpdate, IsLoaded

### Contact_Position_AfterUpdate

**Type:** Private Sub  
**Lines:** 7  

**Calls:** Contact_Position_AfterUpdate, IsLoaded, WriteRevisionHistoryRecord

### Contact_Surname_AfterUpdate

**Type:** Private Sub  
**Lines:** 7  

**Calls:** WriteRevisionHistoryRecord, Contact_Surname_AfterUpdate, IsLoaded

### Contact_Type_AfterUpdate

**Type:** Private Sub  
**Lines:** 7  

**Calls:** WriteRevisionHistoryRecord, IsLoaded, Contact_Type_AfterUpdate

### DeleteRec_Click

**Type:** Private Sub  
**Lines:** 43  

**Calls:** DeleteRec_Click, IsLoaded, WriteRevisionHistoryRecord

**Complexity Notes:**
- ⚠️ High branching (7 If statements)

### Form_BeforeUpdate

**Type:** Private Sub  
**Lines:** 8  
**Parameters:** `Cancel As Integer`  

**Calls:** IsLoaded, Form_BeforeUpdate

### VA_Pack_Addressee_AfterUpdate

**Type:** Private Sub  
**Lines:** 29  

**Calls:** Fields, VA_Pack_Addressee_AfterUpdate, OpenRecordset

**Complexity Notes:**
- ⚠️ Uses SendKeys

