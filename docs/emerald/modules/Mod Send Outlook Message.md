# Module: Mod Send Outlook Message

**Type:** Standard  
**Lines of Code:** 53  
**Source:** `ms_access_files\emerald\Modules\Mod Send Outlook Message.bas`

## Dependencies

**Module Dependencies:**
- objOutlook
- Session
- Attachments
- Recipients

**External References:**
- Outlook.Application

## Procedures

### SendOutlookMessage

**Type:** Public Sub  
**Lines:** 50  
**Parameters:** `Recip As String, Optional fileName As String, Optional SubText As String, Optional BodyText As String, Optional CCText As String`  

**Calls:** Add, SendOutlookMessage, CreateItem, SendAndReceive, CreateObject

