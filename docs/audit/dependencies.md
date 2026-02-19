# Dependency Analysis

## Module Dependencies

### Form_Change Password
- External: RecSet, Actdatabase

### Form_Configure Entrepreneur Company VA Pack Audit Detail
- External: RecSet, Actdatabase

### Form_Edit VA Pack Audit Status
- External: RecSet, HisRecSet, Actdatabase

### Form_Entrepreneur Company Principal Project List
- External: Actdatabase

### Form_Opening Dialog
- External: RecSet, Actdatabase

### basRelink
- External: db, ws, DBEngine, fso

### Mod Export Excel
- External: RecSet, Actdatabase

### Mod Send Outlook Message
- External: objOutlook, Session, Attachments, Recipients

## Table Usage

### Access
- Module: basRelink

### DatabaseUsers
- Module: Form_Change Password
- Module: Form_Opening Dialog

### Else
- Module: basRelink

### End
- Module: Form_Edit VA Pack Audit Status
- Module: basRelink

### Entrepreneur
- Module: Form_Configure Entrepreneur Company VA Pack Audit Detail
- Module: Form_Edit VA Pack Audit Status
- Module: Form_Entrepreneur Company Principal Project List
- Query: Qry Entrepreneur Company VA Pack Audit Detail Config List

### Entrepreneur Company Principal Projects
- Form: Configure Entrepreneur Company VA Pack Audit Detail

### Entrepreneur Company VA Pack Audit Detail
- Query: Qry Entrepreneur Company VA Pack Audit Detail Config List

### Entrepreneur Company VA Pack Audit Status History
- Form: SubFrm VA Pack Audit Status History

### HisRecSet
- Module: Form_Edit VA Pack Audit Status

### MsgBox
- Module: Form_Change Password

### Next
- Module: Form_Configure Entrepreneur Company VA Pack Audit Detail

### Qry
- Module: Form_Entrepreneur Company Principal Project List
- Query: Qry Entrepreneur Company VA Pack Audit Detail Not in Config List

### Qry Entrepreneur Company VA Pack Audit Detail Config List
- Query: Qry Entrepreneur Company VA Pack Audit Detail Not in Config List

### RecSet
- Module: Form_Edit VA Pack Audit Status

### SQL
- Module: basRelink

### Temp
- Module: Form_Edit VA Pack Audit Status

### Temp VA Pack Audit Score Detail
- Form: SubFrm VA Pack Audit Score Detail

### VA
- Module: Form_Entrepreneur Company Principal Project List

### VA Pack Audit Score Template
- Form: Add and Edit Audit Check List
- Query: Qry Entrepreneur Company VA Pack Audit Detail Not in Config List

### VAPackAuditStatus
- Query: Qry Company Principal Project List

### dashboard
- Module: Mod Utilities

### the
- Module: Mod Export Excel

### vwPurpleAuditCompanyPrincipalProjectList
- Query: Qry Company Principal Project List

### zstblODBC
- Module: basRelink

### zstblODBC_db
- Query: qryLinkODBC

### zstblODBC_tables
- Query: qryLinkODBC

