# Dependency Analysis

## Module Dependencies

### Form_Add and Edit Company Programme Year
- External: Actdatabase, RecSet

### Form_Add and Edit Non Graduate Reason
- External: Actdatabase

### Form_Certificate Mail Merge
- External: QryRecSet, Actdatabase, CompYrRecSet, RecSet

### Form_Change Password
- External: Actdatabase, RecSet

### Form_Company Add Allocation List
- External: Actdatabase, AllRecSet, RecSet

### Form_Company Graduating List
- External: Actdatabase

### Form_Company Ignition List
- External: Actdatabase

### Form_Company List
- External: Actdatabase

### Form_Company On Programme List
- External: Actdatabase

### Form_Company Raizcorpossible List
- External: Actdatabase

### Form_Contract Mail Merge
- External: QryRecSet, Actdatabase, EntRecSet, RecSet

### Form_Edit Company Allocation
- External: Actdatabase, RecSet

### Form_Edit Company Programme Year Status
- External: Actdatabase, RecSet

### Form_Edit Company Status
- External: Actdatabase, RecSet

### Form_Lump Sum Allocation Dialog
- External: QryDef, Actdatabase, QryRecSet, RecSet

### Form_Lump Sum Allocation
- External: CompRecSet, PgmYrHistRecSet, RecSet, PgmYrRecSet, Actdatabase, CompHistRecSet, PrinProjRecSet

### Form_Monthly Billings Date Dialog
- External: QryDef, Actdatabase, QryRecSet, RecSet

### Form_Monthly Billings
- External: Actdatabase, BillRecSet, RecSet

### Form_Opal Scorecard Report Dialog
- External: TblRecSet, QryDef, Actdatabase, RecSet

### Form_Opening Dialog
- External: db, PRecSet, RecSet, Actdatabase, rs

### Form_Principal Project List
- External: Actdatabase

### Form_Report Menu
- External: Actdatabase, RecSet

### Form_Report Writer Dialog
- External: Actdatabase, ComRecSet, RecSet

### Form_SubFrm Edit Company Principal Project
- External: Actdatabase, RecSet2, RecSet

### Form_SubFrm Entrepreneur Company Areas of Operation
- External: Actdatabase, RecSet

### Form_SubFrm Entrepreneur Company Commodities
- External: Actdatabase, RecSet

### Form_SubFrm Principal Project Pillars
- External: Actdatabase

### basRelink
- External: fso, DBEngine, ws, db

### Mod Export Excel
- External: EPRecSet, EntRecSet, ProdRecSet, QryRecSet, RecSet, QryDef, Actdatabase, OpsRecSet, SourcedRecSet, ProjRecSet

### Mod Send Outlook Message
- External: Recipients, Attachments, objOutlook, Session

## Table Usage

### Access
- Module: basRelink

### ApplicationVersions
- Module: Form_Opening Dialog

### Beacon
- Module: Mod Export Excel

### Certificate
- Module: Form_Certificate Mail Merge

### Commitment
- Module: Form_Contract Mail Merge

### CompHistRecSet
- Module: Form_Lump Sum Allocation

### CompanyProgrammeYearStatus
- Form: Add and Edit Company Programme Year Status
- Query: Qry Get Last Programme Year Info by Company
- Query: Qry Get Last Programme Year Info for Report Writer
- Query: Qry Principal Project List Allocation
- Query: Qry Principal Project List Main Dashboard
- Query: Qry SubRpt Companies in Principal SD Letter
- Query: Qry SubRpt Principal Project Allocation Audit Replaced Companies
- Query: SubQry Opal Scorecard Source

### CompanyStatus
- Form: Add and Edit Company Status
- Query: Qry Company Lump Sum Allocation List
- Query: Qry Report Writer
- Query: Qry SubRpt Principal Project Allocation Audit Replaced Companies
- Query: SubQry Opal Scorecard Source

### Contract
- Module: Form_Contract Mail Merge

### DatabaseUsers
- Module: Form_Change Password
- Module: Form_Opening Dialog
- Module: Form_Report Writer Dialog
- Form: Company Graduating List
- Form: Company Ignition List
- Form: Company On Programme List
- Query: Qry Report Principal SD Letter New Allocation

### Delivery
- Module: Form_Company Graduating List
- Module: Form_Company Ignition List
- Module: Form_Company List
- Module: Form_Company On Programme List
- Module: Form_Opening Dialog
- Module: Form_Principal Project List
- Module: Form_Report Writer Dialog

### Delivery Locations
- Query: Qry Company Lump Sum Allocation List
- Query: Qry Company Monthly Billing List Temp
- Query: Qry Company Monthly Billing List
- Query: Qry Report Writer
- Query: Qry SubRpt Principal Project Allocation Audit Replaced Companies
- Query: Qry SubRpt Principal Project Pillar Delivery Locations
- Query: SubQry Export Commitment Fee Information for Notification
- Query: SubQry Opal Scorecard Source
- Query: SubQry Rpt Part Sponsorship History
- Query: SubQry Rpt Principal Project Allocation for Finance Criteria

### Distance
- Module: Mod Export Excel

### Distribution
- Module: Form_Company Raizcorpossible List

### Distribution Models
- Query: Qry Report Active Companies Email
- Query: Qry Report Raizcorpossible Companies Email

### Divisions
- Module: Form_Company Raizcorpossible List

### Else
- Module: Form_Lump Sum Allocation
- Module: basRelink

### Email
- Module: Form_Contract Mail Merge
- Module: Form_Edit Email Recipient List

### Email Recipient List
- Form: Edit Email Recipient List

### End
- Module: Form_Certificate Mail Merge
- Module: Form_Company Add Allocation List
- Module: Form_Lump Sum Allocation
- Module: Form_Opal Scorecard Report Dialog
- Module: Form_SubFrm Edit Company Principal Project
- Module: basRelink

### Entrepreneur
- Module: Form_Add and Edit Company Programme Year
- Module: Form_Add and Edit Non Graduate Reason
- Module: Form_Certificate Mail Merge
- Module: Form_Company Add Allocation List
- Module: Form_Edit Company Allocation
- Module: Form_Edit Company Programme Year Status
- Module: Form_Edit Company Status
- Module: Form_Lump Sum Allocation
- Module: Form_Report Writer Dialog
- Module: Form_View and Edit Monthly Billings
- Module: Form_SubFrm Edit Company Principal Project
- Module: Form_SubFrm Entrepreneur Company Areas of Operation
- Module: Form_SubFrm Entrepreneur Company Commodities
- Module: Form_SubFrm Entrepreneur Company Extra Sponsor Payments
- Module: Form_SubFrm Principal Project Pillars
- Module: Mod Export Excel
- Query: JB Check Company Allocations
- Query: JB Issue with Monthly Billings
- Query: JB Qry Reverse Sept Monthly Billings
- Query: Qry Company Monthly Billing List
- Query: Qry Count Active Allocated Companies by Principal Project Pillar
- Query: Qry Count Exited Companies by Principal Project Pillar
- Query: Qry Count Exited Need Replacement by Principal Project Pillar
- Query: Qry Count Number Months Billed by Company PP and Project Pillar
- Query: Qry Count Principal Projects by Company
- Query: Qry Count Total Companies Allocated Lump Sum 1 Principal Project
- Query: Qry Entrepreneur Company Extra Sponsor Amount List
- Query: Qry Entrepreneur Company Sub Products
- Query: Qry Get Companies for Certificate Mail Merge
- Query: Qry Get Companies for Lump Sum Allocation
- Query: Qry Get Last Billing Date by EP Company Principal Project
- Query: Qry Get Last Note Date by Entrepreneur
- Query: Qry Get Last Programme Year ID by Company
- Query: Qry Get Monthly Billing Information
- Query: Qry Opal Tag Programme Yr and Eligible for Graduation
- Query: Qry Principal Project List Allocation
- Query: Qry Principal Project List Main Dashboard
- Query: Qry Report Number Companies Ignited by Product
- Query: Qry Report SD Alocations Not Notified
- Query: Qry SubRpt Companies in Principal SD Letter
- Query: Qry Sum Extra Sponsor Element Allocated
- Query: Qry Sum Extra Sponsor Element Payments by Company
- Query: Qry Sum Replacement Amount Allocated by Replacement For
- Query: Qry Sum Total Allocated Amt by Company
- Query: Qry Sum Total Billed by Company and Project Pillar
- Query: Qry Sum Total Billed by Company PP and Project Pillar
- Query: Qry Sum Total Billed by Principal Project
- Query: Qry Sum Total Sponsorship by Principal Project Pillar
- Query: SubQry Company Needs Replacement List
- Query: SubQry Export Commitment Fee Information for Notification
- Query: SubQry Rpt Companies Needs Replacement
- Query: SubQry Rpt Delivery vs Exited Entrepreneurs
- Query: SubQry Sum Total Replaced Billed to Date by Prin Project Pillar
- Query: SubQry Sum Total Replaced Selection Fee by Prin Project Pillar

### Entrepreneur Company
- Form: Add and Edit Entrepreneur Company
- Form: Edit Company Allocation
- Form: SubFrm Entrepreneur Company Supporting Documents
- Query: JB Check Company Allocations
- Query: JB Issue with Monthly Billings
- Query: JB Qry Reverse Sept Monthly Billings
- Query: Qry Company Lump Sum Allocation List
- Query: Qry Company Monthly Billing List Temp
- Query: Qry Company Monthly Billing List
- Query: Qry Count Active Allocated Companies by Principal Project Pillar
- Query: Qry Count Companies by Principal Project Allocation Report
- Query: Qry Count Current Blank Year Companies by Principal Project
- Query: Qry Count Current Blank Year Entrepreneurs by Principal Project
- Query: Qry Count Current Future Year Companies by Principal Project
- Query: Qry Count Current Future Year Entrepreneurs by Principal Project
- Query: Qry Count Current Graduated Companies by Principal Project
- Query: Qry Count Current Graduated Entrepreneurs by Principal Project
- Query: Qry Count Current On Programme Companies by Principal Project
- Query: Qry Count Current On Programme EPs by Principal Project
- Query: Qry Count Exited Companies by Principal Project Pillar
- Query: Qry Count Exited Need Replacement by Principal Project Pillar
- Query: Qry Get Companies for Certificate Mail Merge
- Query: Qry Get Companies for Lump Sum Allocation
- Query: Qry Get Entrepreneurs for Contract Mail Merge
- Query: Qry Get Last Programme Year Info for Report Writer
- Query: Qry Opal Scorecard Get Active Companies Continued
- Query: Qry Opal Scorecard Get Active Companies New
- Query: Qry Opal Scorecard Get Active Companies Stopped
- Query: Qry Opal Tag Programme Yr and Eligible for Graduation
- Query: Qry Report Active Companies Email
- Query: Qry Report Raizcorpossible Companies Email
- Query: Qry Report SD Alocations Not Notified
- Query: Qry Report Writer
- Query: Qry SubRpt Companies in Principal SD Letter
- Query: Qry SubRpt Principal Project Allocation Audit Replaced Companies
- Query: SubQry Company Needs Replacement List
- Query: SubQry Export Commitment Fee Information for Notification
- Query: SubQry Opal Scorecard Get Active Companies Stopped
- Query: SubQry Opal Scorecard Source
- Query: SubQry Rpt Companies Needs Replacement
- Query: SubQry Rpt Part Sponsorship History
- Query: SubQry Rpt Principal Project Allocation for Finance Criteria
- Query: SubQry Sum Total Replaced Billed to Date by Prin Project Pillar
- Query: SubQry Sum Total Replaced Selection Fee by Prin Project Pillar

### Entrepreneur Company Areas of Operation
- Form: SubFrm Entrepreneur Company Areas of Operation

### Entrepreneur Company Commodities
- Form: SubFrm Entrepreneur Company Commodities

### Entrepreneur Company Extra Sponsor Elements
- Form: Add Company Extra Sponsor Element
- Form: Edit Company Extra Sponsor Element
- Query: Qry Entrepreneur Company Extra Sponsor Amount List
- Query: Qry Sum Extra Sponsor Element Allocated

### Entrepreneur Company Extra Sponsor Payments
- Form: SubFrm Entrepreneur Company Extra Sponsor Payments
- Query: Qry Sum Extra Sponsor Element Payments by Company

### Entrepreneur Company Monthly Billings
- Form: Add Company Monthly Billing
- Form: Edit Company Monthly Billing
- Query: JB Issue with Monthly Billings
- Query: JB Qry Reverse Sept Monthly Billings
- Query: Qry Company Monthly Billing List
- Query: Qry Count Number Months Billed by Company PP and Project Pillar
- Query: Qry Get Last Billing Date by EP Company Principal Project
- Query: Qry Sum Total Billed by Company and Project Pillar
- Query: Qry Sum Total Billed by Company PP and Project Pillar
- Query: Qry Sum Total Billed by Principal Project
- Query: SubQry Sum Total Replaced Billed to Date by Prin Project Pillar

### Entrepreneur Company Principal Projects
- Form: SubFrm Edit Company Principal Project
- Query: JB Check Company Allocations
- Query: JB Issue with Monthly Billings
- Query: JB Qry Reverse Sept Monthly Billings
- Query: Qry Company Monthly Billing List Temp
- Query: Qry Company Monthly Billing List
- Query: Qry Count Active Allocated Companies by Principal Project Pillar
- Query: Qry Count Companies by Principal Project Allocation Report
- Query: Qry Count Current Blank Year Companies by Principal Project
- Query: Qry Count Current Blank Year Entrepreneurs by Principal Project
- Query: Qry Count Current Future Year Companies by Principal Project
- Query: Qry Count Current Future Year Entrepreneurs by Principal Project
- Query: Qry Count Current Graduated Companies by Principal Project
- Query: Qry Count Current Graduated Entrepreneurs by Principal Project
- Query: Qry Count Current On Programme Companies by Principal Project
- Query: Qry Count Current On Programme EPs by Principal Project
- Query: Qry Count Exited Companies by Principal Project Pillar
- Query: Qry Count Exited Need Replacement by Principal Project Pillar
- Query: Qry Count Number Months Billed by Company PP and Project Pillar
- Query: Qry Count Principal Projects by Company
- Query: Qry Count Total Companies Allocated Lump Sum 1 Principal Project
- Query: Qry Get Entrepreneurs for Contract Mail Merge
- Query: Qry Get Last Programme Year Info for Report Writer
- Query: Qry Get Monthly Billing Information
- Query: Qry Principal Project List Allocation
- Query: Qry Principal Project List Main Dashboard
- Query: Qry Report SD Alocations Not Notified
- Query: Qry SubRpt Companies in Principal SD Letter
- Query: Qry SubRpt Principal Project Allocation Audit Replaced Companies
- Query: Qry Sum Replacement Amount Allocated by Replacement For
- Query: Qry Sum Total Allocated Amt by Company
- Query: Qry Sum Total Billed by Company and Project Pillar
- Query: Qry Sum Total Billed by Company PP and Project Pillar
- Query: Qry Sum Total Sponsorship by Principal Project Pillar
- Query: Qry Update Contract Printed Box
- Query: SubQry Company Needs Replacement List
- Query: SubQry Rpt Companies Needs Replacement
- Query: SubQry Rpt Principal Project Allocation for Finance Criteria
- Query: SubQry Sum Total Replaced Billed to Date by Prin Project Pillar
- Query: SubQry Sum Total Replaced Selection Fee by Prin Project Pillar

### Entrepreneur Company Programme Year Status History
- Form: SubFrm Company Programme Year Status History

### Entrepreneur Company Programme Years
- Form: Add and Edit Company Programme Year
- Query: JB Check Company Allocations
- Query: JB Issue with Monthly Billings
- Query: JB Qry Reverse Sept Monthly Billings
- Query: Qry Company Monthly Billing List Temp
- Query: Qry Company Monthly Billing List
- Query: Qry Count Active Allocated Companies by Principal Project Pillar
- Query: Qry Count Companies by Principal Project Allocation Report
- Query: Qry Count Current Blank Year Companies by Principal Project
- Query: Qry Count Current Blank Year Entrepreneurs by Principal Project
- Query: Qry Count Current Future Year Companies by Principal Project
- Query: Qry Count Current Future Year Entrepreneurs by Principal Project
- Query: Qry Count Current Graduated Companies by Principal Project
- Query: Qry Count Current Graduated Entrepreneurs by Principal Project
- Query: Qry Count Current On Programme Companies by Principal Project
- Query: Qry Count Current On Programme EPs by Principal Project
- Query: Qry Count Exited Companies by Principal Project Pillar
- Query: Qry Count Exited Need Replacement by Principal Project Pillar
- Query: Qry Get Companies for Certificate Mail Merge
- Query: Qry Get Entrepreneurs for Contract Mail Merge
- Query: Qry Get Last Programme Year ID by Company
- Query: Qry Get Last Programme Year Info by Company
- Query: Qry Get Last Programme Year Info for Report Writer
- Query: Qry Get Monthly Billing Information
- Query: Qry Opal Tag Programme Yr and Eligible for Graduation
- Query: Qry Principal Project List Allocation
- Query: Qry Principal Project List Main Dashboard
- Query: Qry Report Number Companies Ignited by Product
- Query: Qry Report SD Alocations Not Notified
- Query: Qry SubRpt Companies in Principal SD Letter
- Query: Qry SubRpt Principal Project Allocation Audit Replaced Companies
- Query: Qry Sum Total Billed by Company and Project Pillar
- Query: Qry Sum Total Billed by Company PP and Project Pillar
- Query: Qry Update Certificate Printed Box
- Query: Qry Update Commitment Fee Invoiced Box
- Query: SubQry Company Needs Replacement List
- Query: SubQry Export Commitment Fee Information for Notification
- Query: SubQry Opal Scorecard Source
- Query: SubQry Rpt Companies Needs Replacement
- Query: SubQry Rpt Part Sponsorship History
- Query: SubQry Rpt Principal Project Allocation for Finance Criteria
- Query: SubQry Sum Total Replaced Billed to Date by Prin Project Pillar
- Query: SubQry Sum Total Replaced Selection Fee by Prin Project Pillar

### Entrepreneur Company Status History
- Form: SubFrm Company Status History
- Query: Qry Opal Scorecard Get Active Companies Continued
- Query: Qry Opal Scorecard Get Active Companies New
- Query: Qry Opal Scorecard Get Active Companies Stopped
- Query: SubQry Opal Scorecard Get Active Companies Stopped
- Query: SubQry Rpt Delivery vs Exited Entrepreneurs

### Entrepreneur Company Sub Products
- Form: Add and Edit Entrepreneur Company Sub Products
- Query: Qry Entrepreneur Company Sub Products

### Entrepreneur Notes
- Query: Qry Get Last Note Date by Entrepreneur

### Entrepreneurs
- Module: Form_Edit Company Allocation
- Query: Qry Count Current Blank Year Entrepreneurs by Principal Project
- Query: Qry Count Current Future Year Entrepreneurs by Principal Project
- Query: Qry Count Current Graduated Entrepreneurs by Principal Project
- Query: Qry Count Current On Programme EPs by Principal Project
- Query: Qry Get Companies for Lump Sum Allocation
- Query: Qry Get Division Dist Model and Rec Info by Company
- Query: Qry Get Entrepreneur Recommended Information
- Query: Qry Get Entrepreneurs for Contract Mail Merge
- Query: Qry Get Last Programme Year Info for Report Writer
- Query: Qry Opal Scorecard Get Active Companies Continued
- Query: Qry Opal Scorecard Get Active Companies New
- Query: Qry Report Active Companies Email
- Query: Qry Report Raizcorpossible Companies Email
- Query: Qry Report Writer
- Query: Qry SubRpt Entrepreneurs in Principal SD Letter
- Query: SubQry Opal Scorecard Get Active Companies Stopped
- Query: SubQry Rpt Part Sponsorship History

### IndustryLookup
- Module: Form_Company Graduating List
- Module: Form_Company Ignition List
- Module: Form_Company On Programme List
- Module: Form_Report Writer Dialog
- Query: Qry Report Writer
- Query: SubQry Rpt Part Sponsorship History

### Last
- Module: Mod Export Excel

### Lead
- Module: Form_Report Writer Dialog

### Lead Types
- Query: Qry Get Entrepreneur Recommended Information

### MsgBox
- Module: Form_Change Password

### Next
- Module: basRelink

### NonGraduateReason
- Module: Form_Add and Edit Non Graduate Reason
- Form: Add and Edit Non Graduate Reason
- Query: Qry Get Last Programme Year Info by Company
- Query: SubQry Opal Scorecard Source

### PgmYrRecSet
- Module: Form_Lump Sum Allocation

### PrimaryTenants
- Module: Form_Add and Edit Primary Tenant
- Form: Add and Edit Primary Tenant

### PrinProjRecSet
- Module: Form_Lump Sum Allocation

### Principal
- Module: Form_Company Graduating List
- Module: Form_Company Ignition List
- Module: Form_Company List
- Module: Form_Company On Programme List
- Module: Form_Company Raizcorpossible List
- Module: Form_Principal List
- Module: Form_Principal Project List
- Module: Form_Report Writer Dialog
- Module: Form_SubFrm Edit Company Principal Project
- Module: Form_SubFrm Principal Project Pillar Sponsor Elements
- Module: Form_SubFrm Principal Project Pillar Sub Products
- Module: Form_SubFrm Principal Project Pillars
- Module: Form_SubFrm Total Billed To Date by Company PP
- Module: Mod Export Excel
- Query: Qry Calcluate Extra Sponsor Element Amount Remaining
- Query: Qry Count Companies by Principal Project Allocation Report
- Query: Qry Count Current Blank Year Companies by Principal Project
- Query: Qry Count Current Future Year Companies by Principal Project
- Query: Qry Count Current Graduated Companies by Principal Project
- Query: Qry Count Current On Programme Companies by Principal Project
- Query: Qry Get Amount Remaining by Principal Project Pillar
- Query: Qry Get Entrepreneur Sourced From by Principal Project
- Query: Qry Report Principal SD Letter New Allocation
- Query: Qry SubFrm Principal Project Pillar Supporting Documents
- Query: Qry SubRpt Principal Project Pillar Delivery Locations
- Query: Qry Sum Total Spend by Principal Project
- Query: SubQry Rpt Principal Project Allocation for Finance Criteria

### Principal Project Pillar Commodities
- Form: SubFrm Principal Project Pillar Commodities

### Principal Project Pillar Delivery Location
- Form: SubFrm Principal Project Pillar Delivery Location
- Query: Qry SubRpt Principal Project Pillar Delivery Locations

### Principal Project Pillar Sourced From
- Form: SubFrm Principal Project Pillar Sourced From
- Query: Qry Get Entrepreneur Sourced From by Principal Project

### Principal Project Pillar Sponsor Elements
- Form: SubFrm Principal Project Pillar Sponsor Elements
- Query: Qry Calcluate Extra Sponsor Element Amount Remaining
- Query: Qry Entrepreneur Company Extra Sponsor Amount List

### Principal Project Pillar Sub Products
- Form: SubFrm Principal Project Pillar Sub Products
- Query: Qry Entrepreneur Company Sub Products
- Query: Qry Principal Project Sub Products

### Principal Project Pillars
- Form: SubFrm Principal Project Pillars
- Query: JB Check Company Allocations
- Query: JB Issue with Monthly Billings
- Query: JB Qry Reverse Sept Monthly Billings
- Query: Qry Calcluate Extra Sponsor Element Amount Remaining
- Query: Qry Company Monthly Billing List Temp
- Query: Qry Company Monthly Billing List
- Query: Qry Count Companies by Principal Project Allocation Report
- Query: Qry Count Current Blank Year Companies by Principal Project
- Query: Qry Count Current Blank Year Entrepreneurs by Principal Project
- Query: Qry Count Current Future Year Companies by Principal Project
- Query: Qry Count Current Future Year Entrepreneurs by Principal Project
- Query: Qry Count Current Graduated Companies by Principal Project
- Query: Qry Count Current Graduated Entrepreneurs by Principal Project
- Query: Qry Count Current On Programme Companies by Principal Project
- Query: Qry Count Current On Programme EPs by Principal Project
- Query: Qry Count Total Companies Allocated Lump Sum 1 Principal Project
- Query: Qry Entrepreneur Company Extra Sponsor Amount List
- Query: Qry Get Amount Remaining by Principal Project Pillar
- Query: Qry Get Entrepreneur Sourced From by Principal Project
- Query: Qry Get Last Programme Year Info for Report Writer
- Query: Qry Principal Project List Allocation
- Query: Qry Principal Project List Main Dashboard
- Query: Qry Principal Project Pillar List
- Query: Qry Principal Project Sub Products
- Query: Qry Report SD Alocations Not Notified
- Query: Qry SubFrm Principal Project Pillar Supporting Documents
- Query: Qry SubRpt Companies in Principal SD Letter
- Query: Qry SubRpt Principal Project Allocation Audit Replaced Companies
- Query: Qry Sum Total Billed by Principal Project
- Query: Qry Sum Total Spend by Principal Project
- Query: SubQry Company Needs Replacement List
- Query: SubQry Rpt Companies Needs Replacement
- Query: SubQry Rpt Principal Project Allocation for Finance Criteria
- Report: Calibri

### Principal Project Products Sold
- Form: SubFrm Principal Project Products Sold
- Report: Calibri

### Principal Projects
- Form: Add and Edit Principal Project
- Query: JB Check Company Allocations
- Query: JB Issue with Monthly Billings
- Query: JB Qry Reverse Sept Monthly Billings
- Query: Qry Calcluate Extra Sponsor Element Amount Remaining
- Query: Qry Company Monthly Billing List Temp
- Query: Qry Company Monthly Billing List
- Query: Qry Count Total Companies Allocated Lump Sum 1 Principal Project
- Query: Qry Entrepreneur Company Extra Sponsor Amount List
- Query: Qry Get Entrepreneur Recommended Information
- Query: Qry Get Last Programme Year Info for Report Writer
- Query: Qry Get Principal Projects for Finance Audit Report
- Query: Qry Principal Project List Allocation
- Query: Qry Principal Project List Main Dashboard
- Query: Qry Principal Project List
- Query: Qry Principal Project Pillar List
- Query: Qry Principal Project Sub Products
- Query: Qry Report Principal SD Letter New Allocation
- Query: Qry Report SD Alocations Not Notified
- Query: Qry SubRpt Principal Project Allocation Audit Replaced Companies
- Query: SubQry Company Needs Replacement List
- Query: SubQry Rpt Principal Project Allocation for Finance Criteria

### Principals
- Form: Add and Edit Principal
- Query: JB Check Company Allocations
- Query: JB Issue with Monthly Billings
- Query: JB Qry Reverse Sept Monthly Billings
- Query: Qry Calcluate Extra Sponsor Element Amount Remaining
- Query: Qry Company Monthly Billing List Temp
- Query: Qry Company Monthly Billing List
- Query: Qry Entrepreneur Company Extra Sponsor Amount List
- Query: Qry Get Entrepreneur Recommended Information
- Query: Qry Get Last Programme Year Info for Report Writer
- Query: Qry Get Principal Projects for Finance Audit Report
- Query: Qry Principal List
- Query: Qry Principal Project List Allocation
- Query: Qry Principal Project List Main Dashboard
- Query: Qry Principal Project List
- Query: Qry Principal Project Pillar List
- Query: Qry Principal Project Sub Products
- Query: Qry Report Principal SD Letter New Allocation
- Query: Qry Report SD Alocations Not Notified
- Query: Qry SubRpt Principal Project Allocation Audit Replaced Companies
- Query: SubQry Company Needs Replacement List
- Query: SubQry Rpt Principal Project Allocation for Finance Criteria

### ProcessStatus
- Query: Qry Report Raizcorp Possibilities

### Products
- Query: Qry Company Lump Sum Allocation List
- Query: Qry Get Entrepreneur Recommended Information
- Query: Qry Get Last Programme Year Info by Company
- Query: Qry Get Last Programme Year Info for Report Writer
- Query: Qry Principal Project List Allocation
- Query: Qry Principal Project List Main Dashboard
- Query: Qry Report Number Companies Ignited by Product
- Query: Qry SubRpt Principal Project Allocation Audit Replaced Companies
- Query: SubQry Export Commitment Fee Information for Notification
- Query: SubQry Opal Scorecard Source
- Query: SubQry Rpt Companies Needs Replacement
- Query: SubQry Rpt Part Sponsorship History
- Query: SubQry Rpt Principal Project Allocation for Finance Criteria

### ProgrammeYearLookup
- Query: Qry Principal Project List Allocation
- Query: Qry Principal Project List Main Dashboard

### Prosperator
- Module: Mod Export Excel

### Qry
- Module: Form_Certificate Mail Merge
- Module: Form_Company Add Allocation List
- Module: Form_Company Graduating List
- Module: Form_Company Ignition List
- Module: Form_Company List
- Module: Form_Company On Programme List
- Module: Form_Company Raizcorpossible List
- Module: Form_Contract Mail Merge
- Module: Form_Opal Scorecard Report Dialog
- Module: Form_Principal List
- Module: Form_Principal Project List
- Module: Form_Report Menu
- Module: Form_Report Writer Dialog
- Module: Form_View and Edit Monthly Billings
- Module: Form_SubFrm Edit Company Principal Project
- Module: Mod Export Excel
- Query: Qry Get Last Programme Year Info by Company
- Query: Qry Get Principal Projects for Finance Audit Report
- Query: Qry Get Principal Projects for Finance Report
- Query: Qry Report Delivery vs Exited Entrepreneurs Summary
- Query: Qry Update SD Alocations Notified
- Query: SubQry Rpt Part Sponsorship

### Qry Count Current Blank Year Companies by Principal Project
- Query: Qry Report Principal Project Allocation for Finance Blank Year

### Qry Count Current Blank Year Entrepreneurs by Principal Project
- Query: Qry Report Principal Project Allocation for Finance Blank Year

### Qry Count Current Future Year Companies by Principal Project
- Query: Qry Report Principal Project Allocation for Finance Future Year

### Qry Count Current Future Year Entrepreneurs by Principal Project
- Query: Qry Report Principal Project Allocation for Finance Future Year

### Qry Count Current Graduated Companies by Principal Project
- Query: Qry Report Principal Project Allocation for Finance Graduated

### Qry Count Current Graduated Entrepreneurs by Principal Project
- Query: Qry Report Principal Project Allocation for Finance Graduated

### Qry Count Current On Programme Companies by Principal Project
- Query: Qry Report Principal Project Allocation for Finance On Programme

### Qry Count Current On Programme EPs by Principal Project
- Query: Qry Report Principal Project Allocation for Finance On Programme

### Qry Count Total Companies Allocated Lump Sum 1 Principal Project
- Query: Qry Get Principal Projects for Finance Audit Report

### Qry Get Current Contract Info by Company
- Report: Calibri

### Qry Get Entrepreneur Recommended Information
- Form: SubFrm Entrepreneur Recommended Information

### Qry Get Last Billing Date by EP Company Principal Project
- Query: Qry Get Monthly Billing Information

### Qry Get Last Programme Year ID by Company
- Query: Qry Get Last Programme Year Info by Company
- Query: Qry Get Last Programme Year Info for Report Writer

### Qry Get Last Programme Year Info for Report Writer
- Query: Qry Report Writer

### Qry Report Delivery vs Exited Entrepreneurs
- Query: Qry Report Delivery vs Exited Entrepreneurs Summary
- Report: Calibri

### Qry Report Principal Project Allocation Audit
- Report: Calibri

### Qry Report Principal Quarterly Reports
- Report: Calibri

### Qry Report Principal SD Letter New Allocation
- Report: Calibri

### Qry Report SD Alocations Not Notified
- Query: Qry Update SD Alocations Notified
- Report: Calibri

### Qry SubFrm Principal Project Pillar Supporting Documents
- Form: SubFrm Principal Project Pillar Supporting Documents

### Qry SubRpt Companies in Principal SD Letter
- Report: Calibri

### Qry SubRpt Entrepreneurs in Principal SD Letter
- Report: Calibri

### Qry SubRpt Principal Project Allocation Audit Replaced Companies
- Report: Calibri

### Qry Sum Extra Sponsor Element Allocated
- Query: Qry Calcluate Extra Sponsor Element Amount Remaining

### Qry Sum Extra Sponsor Element Payments by Company
- Query: Qry Entrepreneur Company Extra Sponsor Amount List

### Qry Sum Replacement Amount Allocated by Replacement For
- Query: Qry Company Needs Replacement List

### Qry Sum Total Allocated Amt by Company
- Query: Qry Get Last Programme Year Info for Report Writer
- Query: Qry Principal Project List Allocation
- Query: SubQry Rpt Part Sponsorship History
- Query: SubQry Rpt Part Sponsorship

### Qry Sum Total Billed by Company PP and Project Pillar
- Form: SubFrm Total Billed To Date by Company PP
- Query: Qry Company Monthly Billing List Temp
- Query: Qry Company Needs Replacement List
- Query: Qry Get Monthly Billing Information
- Query: Qry Report Principal Project Allocation for Finance Blank Year
- Query: Qry Report Principal Project Allocation for Finance Future Year
- Query: Qry Report Principal Project Allocation for Finance Graduated
- Query: Qry Report Principal Project Allocation for Finance Nongraduate
- Query: Qry Report Principal Project Allocation for Finance On Programme

### Qry Sum Total Billed by Principal Project
- Query: Qry Principal Project List

### Qry Sum Total Spend by Principal Project
- Query: Qry Get Principal Projects for Finance Audit Report
- Query: Qry Get Principal Projects for Finance Report
- Query: Qry Principal Project List
- Query: Qry Report Principal Project Allocation Audit
- Query: Qry SubRpt Principal Project Allocation Audit Replaced Companies

### Qry Sum Total Sponsorship by Principal Project Pillar
- Query: Qry Get Amount Remaining by Principal Project Pillar

### QryRecSet
- Module: Form_Certificate Mail Merge
- Module: Form_Contract Mail Merge
- Module: Form_Lump Sum Allocation Dialog
- Module: Form_Monthly Billings Date Dialog
- Module: Mod Export Excel

### RecSet
- Module: Form_Add and Edit Company Programme Year
- Module: Form_Company Add Allocation List
- Module: Form_Edit Company Allocation
- Module: Form_Edit Company Programme Year Status
- Module: Form_Edit Company Status
- Module: Form_Lump Sum Allocation
- Module: Form_Monthly Billings
- Module: Form_SubFrm Edit Company Principal Project
- Module: Form_SubFrm Entrepreneur Company Areas of Operation
- Module: Form_SubFrm Entrepreneur Company Commodities

### ReplacementStatusLookup
- Module: Form_Add and Edit Replacement Status
- Form: Add and Edit Replacement Status

### SQL
- Module: basRelink

### SecondaryTenants
- Module: Form_Add and Edit Secondary Tenant
- Form: Add and Edit Secondary Tenant

### Sub Products
- Query: Qry Entrepreneur Company Sub Products
- Query: Qry Principal Project Sub Products

### SubQry
- Module: Mod Export Excel
- Query: Qry Company Needs Replacement List
- Query: Qry Opal Scorecard Count Companies by Pgm Yr Status Not On Pgm
- Query: Qry Opal Scorecard Count Eligible for Graduation All Products
- Query: Qry Opal Scorecard Count Graduated Off D
- Query: Qry Opal Scorecard Count Graduated Off E
- Query: Qry Opal Scorecard Count Graduated Off M
- Query: Qry Opal Scorecard Count Graduated On E
- Query: Qry Opal Scorecard Count Total D Eligible for Graduation
- Query: Qry Opal Scorecard Count Total E Eligible for Graduation
- Query: Qry Opal Scorecard Count Total Eligible for Graduation
- Query: Qry Opal Scorecard Count Total M Eligible for Graduation
- Query: Qry Opal Scorecard Get Active Companies Stopped
- Query: Qry Report Part Sponsorship
- Query: Qry Report Principal Project Product Totals by Delivery Location
- Query: Qry Report Principal Project Totals by Delivery Location

### SubQry Company Needs Replacement List
- Query: Qry Company Needs Replacement List

### SubQry Export Commitment Fee Information for Notification
- Query: Qry Export Commitment Fee Information for Invoice

### SubQry Get Principal Projects for Finance Report
- Query: Qry Get Principal Projects for Finance Report

### SubQry Opal Scorecard Get Active Companies Stopped
- Query: Qry Opal Scorecard Get Active Companies Stopped

### SubQry Opal Scorecard Source
- Query: Qry Opal Scorecard Count Companies by Pgm Yr Status Not On Pgm
- Query: Qry Opal Scorecard Count Eligible for Graduation All Products
- Query: Qry Opal Scorecard Count Graduated Off D
- Query: Qry Opal Scorecard Count Graduated Off E
- Query: Qry Opal Scorecard Count Graduated Off M
- Query: Qry Opal Scorecard Count Graduated On E
- Query: Qry Opal Scorecard Count Total D Eligible for Graduation
- Query: Qry Opal Scorecard Count Total E Eligible for Graduation
- Query: Qry Opal Scorecard Count Total Eligible for Graduation
- Query: Qry Opal Scorecard Count Total M Eligible for Graduation

### SubQry Rpt EP Counts by Principal Project Delivery Location
- Query: Qry Report Principal Project Totals by Delivery Location

### SubQry Rpt Part Sponsorship
- Query: Qry Report Part Sponsorship

### SubQry Sum Current On Prog by Prosperator Principal Proj Product
- Query: Qry Report Principal Project Product Totals by Delivery Location

### SubQry Sum Total Replaced Billed to Date by Prin Project Pillar
- Query: Qry Get Amount Remaining by Principal Project Pillar
- Query: Qry Report RAG

### SubQry Sum Total Replaced Selection Fee by Prin Project Pillar
- Query: Qry Get Amount Remaining by Principal Project Pillar
- Query: Qry Report RAG

### Temp
- Module: Form_Certificate Mail Merge
- Module: Form_Contract Mail Merge
- Module: Form_Lump Sum Allocation Dialog
- Module: Form_Lump Sum Allocation
- Module: Form_Monthly Billings Date Dialog
- Module: Form_Monthly Billings
- Module: Form_Opal Scorecard Report Dialog
- Module: Mod Export Excel
- Query: Qry Company Lump Sum Allocation List
- Query: Qry Company Monthly Billing List Temp
- Query: Qry Export Certificate Mail Merge Information
- Query: Qry Export Commitment Fee Information for Invoice
- Query: Qry Export Contract Mail Merge Information
- Query: Qry Report Summarised Deferred Income
- Query: Qry Update Certificate Printed Box
- Query: Qry Update Commitment Fee Invoiced Box
- Query: Qry Update Contract Printed Box
- Query: SubQry Opal Scorecard Source

### Temp Entrepreneur Companies for Opal Scorecard
- Query: SubQry Opal Scorecard Source

### Temp Entrepreneur Company ID for Lump Sum Allocation
- Query: Qry Company Lump Sum Allocation List

### Temp Entrepreneur Company Monthly Billings
- Query: Qry Company Monthly Billing List Temp

### Temp Entrepreneur ID for Contract Mail Merge
- Query: Qry Export Certificate Mail Merge Information
- Query: Qry Export Commitment Fee Information for Invoice
- Query: Qry Export Contract Mail Merge Information
- Query: Qry Update Certificate Printed Box
- Query: Qry Update Commitment Fee Invoiced Box
- Query: Qry Update Contract Printed Box

### Temp Principal Projects for Finance Report
- Query: Qry Report Summarised Deferred Income

### account
- Module: Mod Export Excel

### by
- Module: Mod Export Excel

### dashboard
- Module: Mod Utilities

### dbo_ApplicationVersions
- Query: Qry Application Versions

### programme
- Module: Form_Opal Scorecard Report Dialog

### the
- Module: Form_Certificate Mail Merge
- Module: Form_Contract Mail Merge
- Module: Form_Opening Dialog
- Module: Mod Export Excel

### vwGarnetCompanyEntrepreneurIgnitionList
- Query: Qry Company Entrepreneur Ignition List

### vwGarnetCompanyList
- Query: Qry Company List

### vwGarnetCompanyPrincipalProjectList
- Query: Qry Company Principal Project List

### vwGarnetCompanyRaizcorpossiblesList
- Query: Qry Company Raizcorpossibles List

### vwGarnetCountCurrentActiveCompaniesbyDeliveryLocation
- Query: Qry Report Active Entrepreneurs by Delivery Location

### vwGarnetCountCurrentActiveEntrepreneursbyDeliveryLocation
- Query: Qry Report Active Entrepreneurs by Delivery Location

### vwGarnetCurrentOnProgCompbyDeliveryLocwithPrincipalProjects
- Query: Qry Report Company Totals by Delivery Location
- Query: Qry Report Principal Project Totals by Delivery Location

### vwGarnetCurrentOnProgEPsbyDeliveryLocwithPrincipalProjects
- Query: SubQry Rpt EP Counts by Principal Project Delivery Location
- Query: SubQry Rpt EP Names by Company by Delivery Location

### vwGarnetExportCompanyInformationforCertificateMailMerge
- Query: Qry Export Certificate Mail Merge Information

### vwGarnetExportEntrepreneurInformationforContractMailMerge
- Query: Qry Export Contract Mail Merge Information

### vwGarnetGetEPReadyforAllocationInfobyCompany
- Query: Qry Company Principal Project List

### vwGarnetPreSumCurrentOnProgbyProsperatorPrinProjProductCrit
- Query: SubQry Sum Current On Prog by Prosperator Principal Proj Product

### vwGarnetReportCompaniesAllocated
- Query: Qry Report Companies Allocated Date Range

### vwGarnetReportCompaniesLeftProgramme
- Query: Qry Report Companies Left Programme Date Range

### vwGarnetReportCompaniesStartedProgramme
- Query: Qry Report Companies Started Programme Date Range

### vwGarnetReportSumDeferredIncomeBalanceNeedsReplacement
- Query: Qry Report Summarised Deferred Income

### vwGarnetReportSumDeferredIncomeFutureYearTotalSponsorship
- Query: Qry Report Summarised Deferred Income

### vwGarnetReportSumDeferredIncomeNGSelectionFeeandBilledDate
- Query: Qry Report Summarised Deferred Income

### vwGarnetReportSumDeferredIncomeOBBalance
- Query: Qry Report Summarised Deferred Income

### vwGarnetReportSumDeferredIncomeOGBSelectionFeeandBilledDate
- Query: Qry Report Summarised Deferred Income

### vwGarnetReportSumDeferredIncomeSEDSpend
- Query: Qry Report Summarised Deferred Income

### vwGarnetReportSumDeferredIncomeTotalSponsorshipNonGraduate
- Query: Qry Report Summarised Deferred Income

### vwGarnetRptAllocationExportGraduatedCompanies
- Module: Mod Export Excel

### vwGarnetRptAllocationExportNonGraduateCompanies
- Module: Mod Export Excel

### vwGarnetRptAllocationExportOnProgrammeandOthersCompanies
- Module: Mod Export Excel

### vwGarnetRptPartSponsorshipHistory
- Query: Qry Report Part Sponsorship History

### vwGarnetRptPrincipalProjectAllocation
- Report: Calibri

### vwGarnetRptPrincipalProjectAllocationAudit
- Query: Qry Report Principal Project Allocation Audit

### vwGarnetRptPrincipalProjectAllocationforFinance
- Query: Qry Report Principal Project Allocation for Finance Blank Year
- Query: Qry Report Principal Project Allocation for Finance Future Year
- Query: Qry Report Principal Project Allocation for Finance Graduated
- Query: Qry Report Principal Project Allocation for Finance Nongraduate
- Query: Qry Report Principal Project Allocation for Finance On Programme

### vwGarnetRptPrincipalQuarterlyReports
- Query: Qry Report Principal Quarterly Reports

### vwGarnetSumTotalBilledbyPrincipalProjectDeliveryLocation
- Query: SubQry Sum Current On Prog by Prosperator Principal Proj Product

### vwPurpleReportPartSponsorship
- Query: SubQry Rpt Part Sponsorship

### vwPurpleReportPartSponsorshipEntrepreneurs
- Query: Qry Report Part Sponsorship Entrepreneurs

### vwPurpleReportRAG
- Query: Qry Report RAG

### vwPurpleReportRaizcorpPossibilities
- Query: Qry Report Raizcorp Possibilities

### your
- Module: Form_Opening Dialog

### zstblODBC
- Module: basRelink

### zstblODBC_db
- Query: qryLinkODBC

### zstblODBC_tables
- Module: basRelink
- Query: qryLinkODBC

