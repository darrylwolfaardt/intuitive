# Module: Mod Send Outlook Message

**Type:** Standard  
**Lines of Code:** 53  
**Source:** `ms_access_files\topaz\Modules\Mod Send Outlook Message.bas`

## Dependencies

**Module Dependencies:**
- Attachments
- Recipients
- objOutlook
- Session

**External References:**
- Outlook.Application

## Procedures

### SendOutlookMessage

**Type:** Public Sub  
**Lines:** 50  
**Parameters:** `Recip As String, Optional fileName As String, Optional SubText As String, Optional BodyText As String, Optional CCText As String`  

**Calls:** SendAndReceive, SendOutlookMessage, CreateObject, Add, CreateItem

