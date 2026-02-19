# Module: Mod Send Outlook Message

**Type:** Standard  
**Lines of Code:** 53  
**Source:** `ms_access_files\vanadium\Modules\Mod Send Outlook Message.bas`

## Dependencies

**Module Dependencies:**
- Attachments
- objOutlook
- Session
- Recipients

**External References:**
- Outlook.Application

## Procedures

### SendOutlookMessage

**Type:** Public Sub  
**Lines:** 50  
**Parameters:** `Recip As String, Optional fileName As String, Optional SubText As String, Optional BodyText As String, Optional CCText As String`  

**Calls:** Add, CreateObject, SendAndReceive, CreateItem, SendOutlookMessage

