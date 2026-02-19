# Data Dictionary

## Amber Distribution Models

- **Amber Distribution Models ID**: Long *
- **Distribution Model ID**: Long

## Amber Products

- **Amber Products ID**: Long *
- **Product ID**: Long

## Archive Entrepreneur Company Pre Ignition Financials

- **Pre Ignition ID**: Long *
- **Entrepreneur Company ID**: Long
- **Date Created**: DateTime
- **Submission Month**: Text
- **Submission Year**: Long
- **Bookkeeper**: Text
- **Turnover**: Double
- **Cost of Sales**: Double
- **Direct Labour Costs**: Double
- **Expenses Salary**: Double
- **Other Income**: Double
- **Salaries**: Double
- **Net Asset Value**: Double
- **Directors**: Long
- **Permanent Staff**: Long
- **Contract Staff**: Long
- **SSMA_TimeStamp**: Binary *

## Archive Submissions Financial Data Edit History

- **Submission Edit History ID**: Long *
- **Entrepreneur Company ID**: Long
- **Record Type**: Text
- **Field Modified**: Text
- **New Value**: Double
- **Modified By**: Text
- **Date Modified**: DateTime
- **SSMA_TimeStamp**: Binary *

## Archive Submissions Principal Spend

- **Principal Spend ID**: Long *
- **Submission ID**: Long
- **Entrepreneur Company Principal Project ID**: Long
- **Principal Spend**: Double
- **SSMA_TimeStamp**: Binary *

## Archive Submissions Status History

- **Submission Status History ID**: Long *
- **Submission ID**: Long
- **Submission Status ID**: Long
- **Submission Status Notes**: Text
- **Date Status Changed**: DateTime
- **Status Modified By**: Text

## Archive Submissions

- **Submission ID**: Long *
- **Entrepreneur Company ID**: Long
- **Date Created**: DateTime
- **Date Books Submitted**: DateTime
- **Submission Month**: Text
- **Submission Year**: Long
- **Bookkeeper**: Text
- **Submission Status ID**: Long
- **Submission Status Notes**: Text
- **Quality Score**: Double
- **Reviewed by Guide**: Boolean
- **Turnover**: Double
- **Cost of Sales**: Double
- **Direct Labour Costs**: Double
- **Expenses Salary**: Double
- **Other Income**: Double
- **Salaries**: Double
- **Net Asset Value**: Double
- **Directors**: Long
- **Permanent Staff**: Long
- **Contract Staff**: Long
- **Date Status Changed**: DateTime
- **Status Modified By**: Text
- **SSMA_TimeStamp**: Binary *

## BookkeeperAssignedDeliveryLocations

- **Assigned Delivery Location ID**: Long *
- **Username**: Text *
- **Delivery Location ID**: Long

## Client Tiers

- **Client Tier ID**: Long *
- **Client Tier**: Text
- **Client Tier Range**: Text

## CompanyProgrammeYearStatus

- **Company Programme Year Status ID**: Long *
- **Programme Year Status**: Text
- **Active**: Boolean
- **Sort Order**: Double
- **SSMA_TimeStamp**: Binary *

## CompanyStatus

- **Company Status ID**: Long *
- **Status**: Text
- **Active**: Boolean
- **Sort Order**: Double
- **SSMA_TimeStamp**: Binary *

## DatabaseUsers Module Permissions

- **Module Permission ID**: Long *
- **Username**: Text *
- **Module Permission**: Text
- **LEVEL**: Text
- **Role**: Text

## DatabaseUsers

- **User ID**: Long *
- **Username** (PK): Text *
- **User Password**: Text
- **LEVEL**: Text
- **ForceChange**: Boolean
- **Delivery Location ID**: Long
- **Department**: Text
- **Email Address**: Text
- **Last Modified By**: Text
- **Date Modified**: DateTime
- **SSMA_TimeStamp**: Binary *
- **First Name**: Text
- **Surname**: Text
- **Cell Phone Number**: Text

## Delivery Locations

- **Delivery Location ID**: Long *
- **Delivery Location**: Text
- **Region**: Text
- **Delivery Location Code**: Text
- **Distribution Model ID**: Long
- **Companies Target**: Long
- **Raizcorpossibles Target**: Long
- **Default Bookkeeper**: Text
- **Manager Username**: Text
- **Active**: Boolean
- **Last Modified By**: Text
- **Date Modified**: DateTime
- **SSMA_TimeStamp**: Binary *

## Distribution Models

- **Distribution Model ID**: Long *
- **Distribution Model**: Text
- **Distribution Model Code**: Text
- **Active**: Boolean
- **SSMA_TimeStamp**: Binary *

## Entrepreneur Company Areas of Operation

- **Entrepreneur Area of Operation ID**: Long *
- **Entrepreneur Company ID**: Long
- **Area of Operation**: Text

## Entrepreneur Company Commodities

- **Entrepreneur Company Commodity ID**: Long *
- **Entrepreneur Company ID**: Long
- **Commodity**: Text

## Entrepreneur Company Pre Ignition Financials

- **Pre Ignition ID**: Long *
- **Entrepreneur Company ID**: Long
- **Date Created**: DateTime
- **Submission Month**: Text
- **Submission Year**: Long
- **Bookkeeper**: Text
- **Turnover**: Double
- **Cost of Sales**: Double
- **Direct Labour Costs**: Double
- **Expenses Salary**: Double
- **Other Income**: Double
- **Salaries**: Double
- **Net Asset Value**: Double
- **Directors**: Long
- **Permanent Staff**: Long
- **Contract Staff**: Long
- **SSMA_TimeStamp**: Binary *

## Entrepreneur Company Principal Projects

- **Entrepreneur Company Principal Project ID**: Long *
- **Date Allocation Created**: DateTime
- **Entrepreneur Company Programme Years ID**: Long
- **Principal Project Pillar ID**: Long
- **Allocated Amount**: Double
- **Monthly Allocated Amount**: Double
- **Selection Fee**: Double
- **Selection Fee Type**: Text
- **Replacement Status**: Text
- **Lump Sum Allocation**: Boolean
- **Replacement For**: Long
- **EP Replaced By**: Long
- **EP Replacement For**: Long
- **Contract Printed**: Boolean
- **Date Contract Signed**: DateTime
- **VA Packs Delivered**: DateTime
- **Modified By**: Text
- **Date Modified**: DateTime
- **SSMA_TimeStamp**: Binary *
- **Element Type**: Text
- **Extra Sponsorship Amount**: Double
- **Frequency of Payments**: Text
- **Payment Amount**: Double
- **VA Pack Audit Status ID**: Long
- **Date VA Pack Audit Status Changed**: DateTime
- **VA Pack Audit Status Changed By**: Text
- **VA Pack Audit Score**: Double
- **SA SDM Notified**: Boolean

## Entrepreneur Company Programme Years

- **Entrepreneur Company Programme Years ID**: Long *
- **Entrepreneur Company ID**: Long
- **Company Programme Year Status ID**: Long
- **Date Status Changed**: DateTime
- **Status Modified By**: Text
- **Non Graduate Reason ID**: Long
- **Product ID**: Long
- **Programme Year**: Text
- **Total Programme Amount**: Double
- **Contract Start Date**: DateTime
- **Contract End Date**: DateTime
- **Committment Fee**: Double
- **Committment Fee Invoiced**: Boolean
- **Monthly or Annually**: Text
- **Strategic or Nonstrategic**: Text
- **Ignition Date**: DateTime
- **Certificate Printed**: Boolean
- **Certificate Number**: Text
- **SSMA_TimeStamp**: Binary *
- **Total Selection Fee**: Double

## Entrepreneur Company

- **Entrepreneur Company ID**: Long *
- **Company Status ID**: Long
- **Exit Notes**: Text
- **Date Status Changed**: DateTime
- **Status Modified By**: Text
- **Company Delivery Location ID**: Long
- **Company Name**: Text
- **Business Address 1**: Text
- **Business Address 2**: Text
- **Business Address 3**: Text
- **Business Postal Code**: Text
- **Website**: Text
- **Industry ID**: Long
- **Brief Description of Business**: Memo
- **Average Monthly Turnover**: Text
- **Years in Business**: Text
- **Date Business Started**: DateTime
- **Permanent Employees**: Double
- **Temporary Employees**: Double
- **Enterprise Type**: Text
- **Trading As**: Text
- **Allocation Notes**: Memo
- **Ring Fencing**: Boolean
- **BEE Level**: Long
- **BEE Certificate Type**: Text
- **BEE Certificate Expire Date**: DateTime
- **CompanyReg**: Text
- **Tax Clearance Expire Date**: DateTime
- **Tax Clearance Certificate Number**: Text
- **Business Registration Date**: DateTime
- **Sworn Affidavit Date**: DateTime
- **VAT Registration Number**: Text
- **Proof of Turnover Letter Date**: DateTime
- **Proof of Turnover Accounting Company Name**: Text
- **Bank Statements Start Date**: DateTime
- **Bank Statements End Date**: DateTime
- **Audited Financials Letter Date**: DateTime
- **Audited Financials Accounting Company Name**: Text
- **Percentage Black Owned**: Double
- **Percentage Women Black Owned**: Double
- **Special Accreditations**: Text
- **Business Premises**: Text
- **Business Premises Other**: Text
- **Monthly Premises Rental**: Double
- **Premises Square Meters**: Double
- **Equipment Insurance**: Boolean
- **Equipment Insurance Amt**: Double
- **Personal Vehicle Insurance**: Boolean
- **Personal Vehicle Insurance Amt**: Double
- **Business Vehicle Insurance**: Boolean
- **Business Vehicle Insurance Amt**: Double
- **Loss of Earnings Insurance**: Boolean
- **Loss of Earnings Insurance Amt**: Double
- **Stock Insurance**: Boolean
- **Stock Insurance Amt**: Double
- **Forex Insurance**: Boolean
- **Forex Insurance Amt**: Double
- **Life Insurance**: Boolean
- **Life Insurance Amt**: Double
- **Personal Medical Aid**: Boolean
- **Personal Medical Aid Amt**: Double
- **Staff Medical Aid**: Boolean
- **Staff Medical Aid Amt**: Double
- **Other Insurance**: Boolean
- **Other Insurance Amt**: Double
- **Other Insurance Explanation**: Text
- **Own Bookkeeper**: Boolean
- **Bookkeeper Avg Monthly Cost**: Double
- **Bookkeeper Rating**: Long
- **Bookkeeper Name**: Text
- **Bookkeeper Software**: Text
- **Other Software Explanation**: Text
- **RC Bookkeeper Assigned**: Text
- **Date RC Bookkeeper Assigned**: DateTime
- **SSMA_TimeStamp**: Binary *
- **Override Status Rules**: Boolean
- **FYE Month**: Text

## Entrepreneurs

- **Entrepreneur ID**: Long *
- **Reference Number**: Long
- **Date Record Created**: DateTime
- **Lead Type ID**: Long
- **Division ID**: Long
- **Date of Birth**: DateTime
- **First Name**: Text
- **Surname**: Text
- **EOI SA Identity Number**: Text
- **EOI Citizenship Type**: Text
- **EOI Date of Naturalisation**: DateTime
- **EOI Business Name**: Text
- **EOI Business Address 1**: Text
- **EOI Business Address 2**: Text
- **EOI Business Address 3**: Text
- **EOI Business Postal Code**: Text
- **EOI Industry ID**: Long
- **EOI Brief Description of Business**: Memo
- **EOI Enterprise Type**: Text
- **EOI Percent of Ownership**: Double
- **EOI Average Monthly Turnover**: Text
- **EOI Years in Business**: Text
- **EOI Do you have a full time job**: Text
- **Entrepreneur Company ID**: Long
- **Shareholding Percentage**: Double
- **Telephone Number**: Text
- **Second Telephone Number**: Text
- **Email Address**: Text
- **Alternative Email Address**: Text
- **Race**: Text
- **Gender**: Text
- **SA Citizen**: Text
- **Identity Number**: Text
- **SAID**: Boolean
- **Profile Created**: Boolean
- **Full Time**: Text
- **Province**: Text
- **Location**: Text
- **Country**: Long
- **Access to PC**: Boolean
- **Access to Laptop**: Boolean
- **Access to Smartphone**: Boolean
- **Quality of Connectivity**: Long
- **Use Tech Resources For Sessions**: Long
- **Source Category**: Text
- **Source Detail**: Text
- **Process Date**: DateTime
- **Pipeline ID**: Long
- **Process Status ID**: Long
- **Process Status Notes**: Text
- **Date Status Changed**: DateTime
- **Status Modified By**: Text
- **Override Status Rules**: Boolean
- **Distribution Model ID**: Long
- **Delivery Location ID**: Long
- **Termination Reason ID**: Long
- **Unqualified Reason ID**: Long
- **Blue Eagle Recommendation Date**: DateTime
- **Blue Eagle Exported**: Boolean
- **Recommended Principal Project ID**: Long
- **Recommended Product ID**: Long
- **Recommended BBBEE Pillar**: Text
- **Primary Entrepreneur**: Text
- **Notes**: Memo
- **Allocation ID**: Long
- **Student ID**: Text
- **Style Questionnaire Score**: Double
- **Style Questionnaire Results**: Text
- **Personal Audit Score**: Double
- **Personal Audit Results**: Text
- **Urgency Result**: Text
- **Financial Literacy Result**: Double
- **Entrepreneurial Assessment Results**: Long
- **EA Date**: DateTime
- **EA Marker**: Text
- **EA Retake Results**: Long
- **EA Retake Date**: DateTime
- **EA Retake Marker**: Text
- **Purple Panel Score**: Double
- **PP Results**: Long
- **Date Panel Held**: DateTime
- **Certified ID Copy**: Boolean
- **Date ID Certified**: DateTime
- **RSA Naturalisation Certificate**: Boolean
- **RSA Naturalisation Issue Date**: DateTime
- **Home Affairs Doc**: Boolean
- **Date Entered South Africa**: DateTime
- **Other Proof of Naturalisation**: Boolean
- **Other Proof Issue Date**: DateTime
- **Employee Payslips**: Boolean
- **Emplouee Number or Start Date**: Text
- **Employee Contracts**: Boolean
- **Employee Contract Start Date**: DateTime
- **EMP 201**: Boolean
- **EMP 201 Last Payment Date**: DateTime
- **IRP5**: Boolean
- **Tax Reference Number**: Text
- **CIPS Documents**: Boolean
- **Sworn Affidavit BEE**: Boolean
- **BBBEE Certificate Issued**: Boolean
- **Tax Clearance Certificate**: Boolean
- **VAT Registration Document**: Boolean
- **Proof of Turnover**: Boolean
- **Minimum Bank Statements**: Boolean
- **Audited Financials**: Boolean
- **Information 1**: Memo
- **Information 2**: Memo
- **Information 3**: Memo
- **Information 4**: Memo
- **Information 5**: Memo
- **OwnedBy**: Text
- **Headhunted By**: Text
- **Headhunted**: Boolean
- **Modified By**: Text
- **Date Modified**: DateTime
- **SSMA_TimeStamp**: Binary *
- **Date Blue Heart Email Sent**: DateTime
- **Other Incubator**: Boolean
- **Other Incubator Text**: Text
- **Access to Tablet**: Boolean
- **Digital State of Business**: Long
- **Digital Fulltime in Business**: Long
- **Digital More Than One Partner**: Long
- **Digital More Than One Business**: Long
- **Digital Bank Account**: Long
- **Digital Fulltime Employees**: Long
- **Digital Signed Employee Contracts**: Long
- **Digital Currently Incubated**: Long
- **Digital Incubation Type**: Long
- **Digital Comodities**: Memo
- **Digital Motivation**: Memo
- **Blue Heart Score Calculated**: Double
- **Date Digital First Meeting Captured**: DateTime
- **SharePoint Link**: Text
- **EOI Ownership Structure**: Text
- **EOI Citizendship Country**: Text

## General Amber

- **Front End Version Number**: Text *
- **Financial Import File Location**: Text

## MonthLkUp

- **Month Number**: Long *
- **Month Name**: Text
- **Last Day**: Integer

## NonGraduateReason

- **Non Graduate Reason ID**: Long *
- **Non Graduate Reason**: Text

## Principal Project Pillars

- **Principal Project Pillar ID**: Long *
- **Principal Project ID**: Long
- **BBBEE Pillar**: Text
- **Amount Sponsored**: Double
- **Number of Companies Required**: Double
- **Does Principal Approve Entrepreneurs**: Boolean
- **Entrepreneur Delivery Date**: DateTime
- **Principal Subsidise Assessment Fee**: Long
- **Subsidised Assessment Amount**: Double
- **Supply Chain Requirement**: Text
- **Supporting Doc Affidavit (EME)**: Boolean
- **Supporting Doc BEE Certificate**: Boolean
- **Supporting Doc Certified ID Copy**: Boolean
- **Supporting Doc CK1 Document**: Boolean
- **Supporting Doc EMP201**: Boolean
- **Supporting Doc Employee Payslips**: Boolean
- **Supporting Doc IRP5**: Boolean
- **Supporting Doc VAT Registration**: Boolean
- **Supporting Doc Proof of Turnover**: Boolean
- **Supporting Doc Tax Clearance Certificate**: Boolean
- **Supporting Doc Other**: Boolean
- **Supporting Doc Other Text**: Text
- **Lump Sum Allocation**: Boolean
- **Scout**: Text
- **Marketing Campaign Required**: Long
- **Principal Campaign Branded**: Long
- **Launch Required**: Long
- **Principal Launch Budget**: Double
- **Raizcorp Launch Budget**: Double
- **Who Arranges Launch**: Long
- **PR Type**: Text
- **Info Session Type**: Text
- **SSMA_TimeStamp**: Binary *
- **DEL Principal Project Pillar Urgency**: Boolean *
- **Principal Project Pillar Urgency**: Byte *

## Principal Projects

- **Principal Project ID**: Long *
- **Principal ID**: Long
- **Sales Brief ID**: Long
- **Sales Brief Number**: Text
- **Version Number**: Double
- **Project Name**: Text
- **Solutions Architect**: Text
- **Contract Type**: Text
- **Principal Project Status ID**: Long
- **Brief Date**: DateTime
- **Contract Start Date**: DateTime
- **Contract End Date**: DateTime
- **Contract Number**: Text
- **Client Tier ID**: Long
- **Entity Contracted**: Text
- **Verification Agency Name**: Text
- **Principal Verified Date**: DateTime
- **Date Principal Requires Packs**: DateTime
- **Reporting Frequency ID**: Long
- **Additional Marketing Costs**: Double
- **Standard Marketing Budget**: Double
- **Last Modified By**: Text
- **Date Modified**: DateTime
- **Active**: Boolean
- **SSMA_TimeStamp**: Binary *
- **Pricing Mode**: Long
- **Date Principal Needs Spend**: DateTime
- **Procurement Commit to Meeting**: Long
- **Key Account Manager**: Text

## Principals

- **Principal ID**: Long *
- **Second Principal ID**: Long *
- **First Principal ID**: Long *
- **Principal** (PK): Text
- **Principal Address 1**: Text
- **Principal Address 2**: Text
- **Principal Address 3**: Text
- **Principal Address 4**: Text
- **Channel Partner ID**: Long
- **Contact First Name**: Text
- **Contact Surname**: Text
- **Contact Email**: Text
- **Marketing Contact First Name**: Text
- **Marketing Contact Surname**: Text
- **Marketing Contact Email**: Text
- **Marketing Contact Phone**: Text
- **Industry ID**: Long
- **Industry Charter**: Text
- **Industry Notes**: Text
- **FYE**: Text
- **Last Modified By**: Text
- **Date Modified**: DateTime
- **Active**: Boolean
- **SSMA_TimeStamp**: Binary *
- **Transformation Contact First Name**: Text
- **Transformation Contact Surname**: Text
- **Transformation Contact Position**: Text
- **Transformation Contact Email**: Text
- **Transformation Contact Cell**: Text
- **Procurement Contact First Name**: Text
- **Procurement Contact Surname**: Text
- **Procurement Contact Position**: Text
- **Procurement Contact Email**: Text
- **Procurement Contact Cell**: Text

## Products

- **Product ID**: Long *
- **Product** (PK): Text
- **Certificate Programme Name**: Text
- **Product Code**: Text
- **Pipeline ID**: Long
- **Last Modified By**: Text
- **Date Modified**: DateTime
- **Active**: Boolean
- **Programme Year Length**: Double
- **SSMA_TimeStamp**: Binary *

## Submission Status

- **Submission Status ID**: Long *
- **Submission Status**: Text
- **Own Bookkeeper Only**: Boolean
- **Sort Order**: Long
- **Active**: Boolean
- **SSMA_TimeStamp**: Binary *

## Submissions Financial Data Edit History

- **Submission Edit History ID**: Long *
- **Entrepreneur Company ID**: Long
- **Record Type**: Text
- **Field Modified**: Text
- **New Value**: Double
- **Modified By**: Text
- **Date Modified**: DateTime
- **SSMA_TimeStamp**: Binary *

## Submissions Principal Spend

- **Principal Spend ID**: Long *
- **Submission ID**: Long
- **Entrepreneur Company Principal Project ID**: Long
- **Principal Spend**: Double
- **SSMA_TimeStamp**: Binary *

## Submissions Status History

- **Submission Status History ID**: Long *
- **Submission ID**: Long
- **Submission Status ID**: Long
- **Submission Status Notes**: Text
- **Date Status Changed**: DateTime
- **Status Modified By**: Text
- **SSMA_TimeStamp**: Binary *

## Submissions

- **Submission ID**: Long *
- **Entrepreneur Company ID**: Long
- **Date Created**: DateTime
- **Date Books Submitted**: DateTime
- **Submission Month**: Text
- **Submission Year**: Long
- **Bookkeeper**: Text
- **Submission Status ID**: Long
- **Submission Status Notes**: Text
- **Quality Score**: Double
- **Reviewed by Guide**: Boolean
- **Turnover**: Double
- **Cost of Sales**: Double
- **Direct Labour Costs**: Double
- **Expenses Salary**: Double
- **Other Income**: Double
- **Salaries**: Double
- **Net Asset Value**: Double
- **Directors**: Long
- **Permanent Staff**: Long
- **Contract Staff**: Long
- **Date Status Changed**: DateTime
- **Status Modified By**: Text
- **SSMA_TimeStamp**: Binary *
- **YTD Turnover**: Double
- **YTD Cost of Sales**: Double
- **YTD Direct Labour Costs**: Double
- **YTD Expenses Salary**: Double
- **YTD Other Income**: Double
- **YTD Salaries**: Double
- **YTD Net Asset Value**: Double
- **Issue New Permanent Staff**: Boolean
- **Issue YTD Does Not Match**: Boolean

## Temp Companies Principal Projects

- **Entrepreneur Company ID**: Long
- **Entrepreneur Company Principal Project ID**: Long
- **Company Total**: Double

## Temp Compliance by Company

- **Delivery Location ID**: Long
- **Delivery Location**: Text
- **RC Bookkeeper Assigned**: Text
- **Entrepreneur Company ID**: Long
- **Company Name**: Text
- **Their Own Bookkeeper**: Text
- **SubmissionDate**: DateTime
- **Submission Status**: Text
- **Issue New Permanent Staff**: Boolean
- **Issue YTD Does Not Match**: Boolean

## Temp Month Year

- **Month Year ID**: Long
- **Crit Submission Month**: Text
- **Crit Submission Year**: Long

## Temp Principal Spend

- **Temp ID**: Long
- **Principal Spend ID**: Long
- **Submission ID**: Long
- **Entrepreneur Company Principal Project ID**: Long
- **Principal Spend**: Double
- **Delete it**: Boolean

## vwAmberCompanyList

- **Company Programme Year Status ID**: Long
- **Distribution Model ID**: Long
- **Company Status ID**: Long
- **Entrepreneur Company ID**: Long
- **Company Name**: Text
- **Programme Year**: Text
- **Product**: Text
- **Delivery Location**: Text
- **RC Bookkeeper Assigned**: Text
- **Own Bookkeeper**: Boolean
- **Last Ignition Date**: DateTime
- **Last Complete Submission Month**: Text
- **Last Complete Submission Year**: Long
- **Last Submission Month**: Text
- **Last Submission Year**: Long

## vwAmberCompanySubmissionList

- **Company Programme Year Status ID**: Long
- **Company Status ID**: Long
- **Entrepreneur Company ID**: Long
- **Company Name**: Text
- **Programme Year**: Text
- **Product**: Text
- **Delivery Location**: Text
- **RC Bookkeeper Assigned**: Text
- **Own Bookkeeper**: Boolean
- **Last Ignition Date**: DateTime
- **Last Status Change**: DateTime
- **Submission Status**: Text
- **Last Submission Month**: Text
- **Last Submission Year**: Long

## vwAmberGetCompaniesNotNonGraduate

- **Entrepreneur Company ID**: Long *
- **Company Delivery Location ID**: Long
- **Company Status ID**: Long
- **Company Name**: Text
- **Own Bookkeeper**: Boolean
- **Date RC Bookkeeper Assigned**: DateTime
- **RC Bookkeeper Assigned**: Text
- **Company Programme Year Status ID**: Long

## vwAmberLastSubmissionIDbyCompany

- **Entrepreneur Company ID**: Long
- **Last Submission ID**: Long

## zstblODBC_db

- **DBID** (PK): Long
- **SelectDB**: Boolean
- **ServerName**: Text *
- **DBName**: Text *
- **Authentication**: Text *
- **UID**: Text
- **PWD**: Text
- **Driver**: Text *
- **DateAdded**: DateTime *

## zstblODBC_tables

- **TableID** (PK): Long
- **Link**: Boolean
- **Hidden**: Boolean
- **TableName**: Text
- **SourceTableName**: Text
- **AfterDDL**: Text
- **Comment**: Text
- **DateAdded**: DateTime *

