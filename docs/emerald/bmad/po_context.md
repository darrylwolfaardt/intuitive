# emerald - Business Logic Overview

## User Interfaces

### Forms

### Add and Edit Appendices

**Purpose:** Add and Edit Appendices
**Data Source:** Appendices LkUp

**Input Fields:**
- RecNum

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit BBBEE Pillar

**Purpose:** Add and Edit BBBEE Pillar
**Data Source:** BBBEE Pillar Sales LkUp

**Input Fields:**
- BBBEE Pillar ID → BBBEE Pillar ID
- BBBEE Pillar Description → BBBEE Pillar Description
- BBBEE Pillar → BBBEE Pillar
- RecNum → =GetXofY(Forms![Frm Add and Edit BBBEE Pillar])

**Actions:**
- MS Sans Serif
- CloseForm
- NewRecord

### Add and Edit Candidates Sourced From

**Purpose:** Add and Edit Candidates Sourced From
**Data Source:** Candidates Sourced From LkUp

**Input Fields:**
- Candidates Sourced From ID → Candidates Sourced From ID
- Candidates Sourced From → Candidates Sourced From
- RecNum → =GetXofY(Forms![Frm Add and Edit Candidates Sourced From])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Channel Partner

**Purpose:** Add and Edit Channel Partner
**Data Source:** Channel Partner LkUp

**Input Fields:**
- Channel Partner ID → Channel Partner ID
- Channel Partner → Channel Partner
- RecNum → =GetXofY([Forms]![Frm Add and Edit Channel Partner])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Client Tender Brief Meeting

**Purpose:** Add and Edit Client Tender Brief Meeting
**Data Source:** Client Tender Brief Meeting LkUp

**Input Fields:**
- RecNum

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Contact Type

**Purpose:** Add and Edit Contact Type
**Data Source:** Contact Type LkUp

**Input Fields:**
- Contact Type ID → Contact Type ID
- Contact Type → Contact Type
- RecNum → =GetXofY([Forms]![Frm Add and Edit Contact Type])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Contract Currency

**Purpose:** Add and Edit Contract Currency
**Data Source:** ContractCurrencyLookup

**Input Fields:**
- Contract Currency ID → Contract Currency ID
- Contract Currency → Contract Currency
- RecNum → =GetXofY([Forms]![Frm Add and Edit Contract Currency])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Contract Duration

**Purpose:** Add and Edit Contract Duration
**Data Source:** Contract Duration LkUp

**Input Fields:**
- Contract Duration ID → Contract Duration ID
- Contract Duration → Contract Duration
- RecNum → =GetXofY([Forms]![Frm Add and Edit Contract Duration])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Contract Type

**Purpose:** Add and Edit Contact Type
**Data Source:** Contract Type LkUp

**Input Fields:**
- Contract Type ID → Contract Type ID
- Contract Type → Contract Type
- RecNum → =GetXofY([Forms]![Frm Add and Edit Contract Type])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Country

**Purpose:** Add and Edit Country
**Data Source:** CountryLookup

**Input Fields:**
- Country ID → Country ID
- Country → Country
- Country Code → Country Code
- Active → Active
- RecNum → =GetXofY([Forms]![Frm Add and Edit Country])

**Actions:**
- MS Sans Serif
- CloseForm
- NewRecord

### Add and Edit Delivery Location Sales

**Purpose:** Add and Edit Delivery Location
**Data Source:** Delivery Locations Sales

**Input Fields:**
- Delivery Location ID → Delivery Location ID
- Delivery Location → Delivery Location
- RecNum → =GetXofY(Forms![Frm Add and Edit Delivery Location Sales])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Distribution Model Proposal

**Purpose:** Add and Edit Distribution Models Proposal
**Data Source:** Distribution Models Proposal

**Input Fields:**
- Distribution Model ID → Distribution Model ID
- Distribution Model → Distribution Model
- RecNum → =GetXofY([Forms]![Frm Add and Edit Distribution Model Proposal])

**Actions:**
- MS Sans Serif
- CloseForm
- NewRecord

### Add and Edit Distribution Model Type

**Purpose:** Add and Edit Distribution Model Type
**Data Source:** Distribution Model Types

**Input Fields:**
- Distribution Model Type ID → Distribution Model Type ID
- Distribution Model Type → Distribution Model Type
- Floor Size → Floor Size
- Capacity → Capacity
- RecNum → =GetXofY([Forms]![Frm Add and Edit Distribution Model Type])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Divisions Proposal

**Purpose:** Add and Edit Divisions Proposal
**Data Source:** Divisions Proposal

**Input Fields:**
- Division ID → Division ID
- Division → Division
- RecNum → =GetXofY([Forms]![Frm Add and Edit Divisions Proposal])

**Actions:**
- MS Sans Serif
- CloseForm
- NewRecord

### Add and Edit Entity Contracted

**Purpose:** Add and Edit Distribution Model Type
**Data Source:** Entity Contracted LkUp

**Input Fields:**
- Entity Contracted ID → Entity Contracted ID
- Entity Contracted → Entity Contracted
- RecNum → =GetXofY([Forms]![Frm Add and Edit Entity Contracted])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Expected Payment Frequency

**Purpose:** Add and Edit Expected Payment Frequency
**Data Source:** ExpectedPaymentFrequencyLookup

**Input Fields:**
- Expected Payment Frequency ID → Expected Payment Frequency ID
- Expected Payment Frequency → Expected Payment Frequency
- RecNum → =GetXofY([Forms]![Frm Add and Edit Expected Payment Frequency])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit External Service Providers

**Purpose:** Add and Edit External Service Providers
**Data Source:** External Service Providers LkUp

**Input Fields:**
- External Service Providers ID → External Service Providers ID
- External Service Providers → External Service Providers
- RecNum → =GetXofY([Forms]![Frm Add and Edit External Service Providers])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Feasibility Study Length

**Purpose:** Add and Edit Feasibility Study Length
**Data Source:** Feasibility Study Length LkUp

**Input Fields:**
- Feasibility Study Length ID → Feasibility Study Length ID
- Feasibility Study Length → Feasibility Study Length
- RecNum → =GetXofY([Forms]![Frm Add and Edit Feasibility Study Length])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Funding Amount Administered By

**Purpose:** Add and Edit Funding Solution
**Data Source:** Funding Amount Administered By LkUp

**Input Fields:**
- Funding Amount Administered By ID → Funding Amount Administered By ID
- Funding Amount Administered By → Funding Amount Administered By
- RecNum → =GetXofY([Forms]![Frm Add and Edit Funding Amount Administered By])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Funding Solution

**Purpose:** Add and Edit Funding Solution
**Data Source:** Funding Solution LkUp

**Input Fields:**
- Funding Solution ID → Funding Solution ID
- Funding Solution → Funding Solution
- RecNum → =GetXofY([Forms]![Frm Add and Edit Funding Solution])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Growth Stage

**Purpose:** Add and Edit Growth Stage
**Data Source:** Growth Stage LkUp

**Input Fields:**
- Growth Stage ID → Growth Stage ID
- Growth Stage → Growth Stage
- RecNum → =GetXofY([Forms]![Frm Add and Edit Growth Stage])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Impact Statistic Type

**Purpose:** Add and Edit Impact Statistic Type
**Data Source:** Impact Statistic Type LkUp

**Input Fields:**
- Impact Statistic Type ID → Impact Statistic Type ID
- Impact Statistic Type → Impact Statistic Type
- RecNum → =GetXofY([Forms]![Frm Add and Edit Impact Statistic Type])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Industry Charter

**Purpose:** Add and Edit Industry Charter
**Data Source:** Industry Charter LkUp

**Input Fields:**
- Industry Charter ID → Industry Charter ID
- Industry Charter → Industry Charter
- RecNum → =GetXofY([Forms]![Frm Add and Edit Industry Charter])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Industry Sales

**Purpose:** Add and Edit Industry Sales
**Data Source:** IndustryLookupSales

**Input Fields:**
- Industry ID → Industry ID
- Industry → Industry
- RecNum → =GetXofY(Forms![Frm Add and Edit Industry Sales])

**Actions:**
- MS Sans Serif
- CloseForm
- NewRecord

### Add and Edit Info Session Type

**Purpose:** Add and Edit Info Session Type
**Data Source:** Info Session Type LkUp

**Input Fields:**
- Info Session Type ID → Info Session Type ID
- Info Session Type → Info Session Type
- RecNum → =GetXofY([Forms]![Frm Add and Edit Info Session Type])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Invoice Day

**Purpose:** Add and Edit Distribution Model Type
**Data Source:** Invoice Day LkUp

**Input Fields:**
- Invoice Day ID → Invoice Day ID
- Invoice Day → Invoice Day
- RecNum → =GetXofY([Forms]![Frm Add and Edit Invoice Day])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Language

**Purpose:** Add and Edit Language
**Data Source:** Language LkUp

**Input Fields:**
- Language ID → Language ID
- Language → Language
- RecNum → =GetXofY([Forms]![Frm Add and Edit Language])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Lead Generated Method

**Purpose:** Add and Edit Lead Generated Method
**Data Source:** Lead Generated Method LkUp

**Input Fields:**
- Lead Generated Method ID → Lead Generated Method ID
- Lead Generated Method → Lead Generated Method
- RecNum → =GetXofY([Forms]![Frm Add and Edit Lead Generated Method])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Lead Report Frequency

**Purpose:** Add and Edit Lead Report Frequency
**Data Source:** Lead Report Frequency LkUp

**Input Fields:**
- Lead Report Frequency ID → Lead Report Frequency ID
- Lead Report Frequency → Lead Report Frequency
- RecNum → =GetXofY([Forms]![Frm Add and Edit Lead Report Frequency])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Other Frameworks

**Purpose:** Add and Edit Other Frameworks
**Data Source:** Other Frameworks LkUp

**Input Fields:**
- Other Framework ID → Other Framework ID
- Other Framework → Other Framework
- RecNum → =GetXofY([Forms]![Frm Add and Edit Other Frameworks])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Other Solutions for Appendix

**Purpose:** Add and Edit Other Solutions for Appendix
**Data Source:** Other Solutions for Appendix LkUp

**Input Fields:**
- RecNum

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Paid For Database

**Purpose:** Add and Edit Paid For Database
**Data Source:** Paid For Database LkUp

**Input Fields:**
- Paid For Database ID → Paid For Database ID
- Paid For Database → Paid For Database
- RecNum → =GetXofY([Forms]![Frm Add and Edit Paid For Database])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Payment Terms

**Purpose:** Add and Edit Payment Terms
**Data Source:** Payment Terms LkUp

**Input Fields:**
- Payment Terms ID → Payment Terms ID
- Payment Terms → Payment Terms
- RecNum → =GetXofY([Forms]![Frm Add and Edit Payment Terms])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Pillar Proposal

**Purpose:** Add and Edit Pillar Proposal
**Data Source:** Pillar Proposal LkUp

**Input Fields:**
- Pillar ID → Pillar ID
- Pillar Description → Pillar Description
- Pillar → Pillar
- Division ID → Division ID
- RecNum → =GetXofY([Forms]![Frm Add and Edit Pillar Proposal])

**Actions:**
- MS Sans Serif
- CloseForm
- NewRecord

### Add and Edit PR Type

**Purpose:** Add and Edit PR Type
**Data Source:** PR Type LkUp

**Input Fields:**
- PR Type ID → PR Type ID
- PR Type → PR Type
- RecNum → =GetXofY([Forms]![Frm Add and Edit PR Type])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Principal Sales

**Purpose:** Add and Edit Principal
**Data Source:** Principals Sales

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Label87 → =[Principal]
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID
- Sales Brief ID → Principal ID
- Principal → Principal
- Physical Address 1 → Physical Address 1
- Physical Address 2 → Physical Address 2
- Physical Address 3 → Physical Address 3
- ... and 6 more

**Actions:**
- Calibri
- CloseForm

### Add and Edit Product Proposal

**Purpose:** Add and Edit Product
**Data Source:** Products Proposal

**Input Fields:**
- Product ID → Product ID
- Product → Product
- Active → Active

**Actions:**
- MS Sans Serif
- CloseForm

### Add and Edit Product Sales

**Purpose:** Add and Edit Product
**Data Source:** Products Sales

**Input Fields:**
- Product ID → Product ID
- Product → Product

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Proposal Delivery Regions

**Purpose:** Proposal Delivery Regions
**Data Source:** Proposal Delivery Regions

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- Proposal ID → Proposal ID
- Division ID → Division ID
- Distribution Model ID → Distribution Model ID
- New Delivery Location → New Delivery Location
- Delivery Location ID → Delivery Location ID
- Geographic Area → Geographic Area
- Delivery Region ID → Delivery Region ID

**Actions:**
- Tahoma
- CloseForm

### Add and Edit Proposal Department Dates

**Purpose:** Add and Edit Proposal Department Dates
**Data Source:** Unbound

**Input Fields:**
- Latest Date to Client
- Date Proposal Needed

**Actions:**
- MS Sans Serif
- CloseForm

### Add and Edit Proposal Lost Reason

**Purpose:** Add and Edit Proposal Lost Reason
**Data Source:** Proposal Lost Reason LkUp

**Input Fields:**
- Proposal Lost Reason ID → Proposal Lost Reason ID
- Proposal Lost Reason → Proposal Lost Reason
- RecNum → =GetXofY([Forms]![Frm Add and Edit Proposal Lost Reason])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Proposal Opportunity Owner Dates

**Purpose:** Add and Edit Proposal Department Dates
**Data Source:** Unbound

**Input Fields:**
- Final Sign Off Date

**Actions:**
- MS Sans Serif
- CloseForm

### Add and Edit Proposal Products

**Purpose:** Proposal Products
**Data Source:** Proposal

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- NotInProposalList
- Proposal ID → Proposal ID

**Actions:**
- Tahoma
- AddToProposal
- CloseForm

### Add and Edit Proposal Status

**Purpose:** Add and Edit Sales Brief Status
**Data Source:** Proposal Status

**Input Fields:**
- Proposal Status ID → Proposal Status ID
- Proposal Status → Proposal Status
- Sort Order → Sort Order
- RecNum → =GetXofY([Forms]![Frm Add and Edit Proposal Status])

**Actions:**
- MS Sans Serif
- CloseForm
- NewRecord

### Add and Edit Proposal Type of Document

**Purpose:** Add and Edit Proposal Type of Document
**Data Source:** Proposal Type of Document LkUp

**Input Fields:**
- Proposal Type of Document ID → Proposal Type of Document ID
- Proposal Type of Document → Proposal Type of Document
- Proposal Max Production Time → Proposal Max Production Time
- Proposal Max Turnaround Time → Proposal Max Turnaround Time
- Proposal Document Definition → Proposal Document Definition
- Proposal Max TAT → Proposal Max TAT
- RecNum → =GetXofY([Forms]![Frm Add and Edit Proposal Type of Document])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Proposal

**Purpose:** Frm Add and Edit Sales Brief
**Data Source:** Proposal

**Input Fields:**
- Calibri
- Calibri
- Calibri
- PrincipalLabel → =[SubFrm Sales Brief Principal].Form!Principal
- Proposal Status ID → Proposal Status ID
- Proposal ID → Proposal ID
- Contract Type → Contract Type
- Contract Duration → Contract Duration
- Contract Duration Other → Contract Duration Other
- Budget Type → Budget Type
- ... and 120 more

**Actions:**
- Calibri
- AddPrincipal
- AddRegion
- EditProposalProducts
- OpportunityOwnerWillWrite
- ProposalDeptWillWrite
- NotifyTeam
- EditViewStatus
- CloseForm

### Add and Edit Roles

**Purpose:** Add and Edit Role
**Data Source:** RoleLookup

**Input Fields:**
- Role ID → Role ID
- Role → Role
- RecNum → =GetXofY(Forms![Frm Add and Edit Roles])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Sales Brief Status

**Purpose:** Add and Edit Sales Brief Status
**Data Source:** Sales Brief Status

**Input Fields:**
- Sales Brief Status ID → Sales Brief Status ID
- Sales Brief Status → Sales Brief Status
- RecNum → =GetXofY([Forms]![Frm Add and Edit Sales Brief Status])

**Actions:**
- MS Sans Serif
- CloseForm
- NewRecord

### Add and Edit Sales Brief

**Purpose:** Frm Add and Edit Sales Brief
**Data Source:** Sales Brief

**Input Fields:**
- Calibri
- Calibri
- PrincipalLabel → =[SubFrm Sales Brief Principal].[Form]![Principal]
- Principal ID → Principal ID
- Sales Brief ID → Sales Brief ID
- Date Created → Date Created
- Solutions Architect → Solutions Architect
- Key Account Manager → Key Account Manager
- Sales Manager → Sales Manager
- How Lead Generated Combo → Channel Partner
- ... and 45 more

**Actions:**
- Calibri
- AddPrincipal
- NotifySolutionsArchitect
- EditViewStatus
- CloseForm

### Add and Edit Sourcing and Selection

**Purpose:** Add and Edit Sourcing and Selection
**Data Source:** Sourcing and Selection LkUp

**Input Fields:**
- Sourcing and Selection ID → Sourcing and Selection ID
- Sourcing and Selection → Sourcing and Selection
- RecNum → =GetXofY([Forms]![Frm Add and Edit Sourcing and Selection])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Sub Products Sales

**Purpose:** Add and Edit Sub Products Sales
**Data Source:** Sub Products Sales

**Input Fields:**
- Sub Product ID → Sub Product ID
- Sub Product → Sub Product
- Frequency → Frequency

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Supply Chain Requirements

**Purpose:** Add and Edit Supply Chain Requirements
**Data Source:** Supply Chain Requirements LkUp

**Input Fields:**
- Supply Chain Requirement ID → Supply Chain Requirement ID
- Supply Chain Requirement → Supply Chain Requirement
- RecNum → =GetXofY([Forms]![Frm Add and Edit Supply Chain Requirements])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Tender Brief Meeting

**Purpose:** Add and Edit Tender Brief Meeting
**Data Source:** Tender Brief Meeting LkUp

**Input Fields:**
- RecNum

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Tender Sources

**Purpose:** Add and Edit Tender Sources
**Data Source:** Tender Sources LkUp

**Input Fields:**
- RecNum

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Top Priorities

**Purpose:** Add and Edit Top Priorities
**Data Source:** Top Priorities LkUp

**Input Fields:**
- Top Priority ID → Top Priority ID
- Top Priority → Top Priority
- RecNum → =GetXofY([Forms]![Frm Add and Edit Top Priorities])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Users

**Purpose:** Add and Edit Users
**Data Source:** DatabaseUsersSales

**Input Fields:**
- User ID → User ID
- Username → Username
- Last Modified By → Last Modified By
- Date Modified → Date Modified
- LEVEL → LEVEL
- User Password → User Password
- Department → Department
- Role → Role
- Email Address → Email Address
- Cell Phone Number → Cell Phone Number
- ... and 1 more

**Actions:**
- MS Sans Serif
- CloseForm
- NewRecord

### Add and Edit Writer Role

**Purpose:** Add and Edit Writer Role
**Data Source:** Writer Role LkUp

**Input Fields:**
- Writer Role ID → Writer Role ID
- Writer Role → Writer Role
- RecNum → =GetXofY([Forms]![Frm Add and Edit Writer Role])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add Sales Brief Procurement Commit to Meeting

**Purpose:** Add and Edit Proposal Department Dates
**Data Source:** Unbound

**Actions:**
- MS Sans Serif
- YesButton
- NoButton
- OkButton

### Change Password

**Purpose:** Password Dialog
**Data Source:** Unbound

**Input Fields:**
- CurrentPassword
- Username
- NewPassword
- ConfirmPassword

**Actions:**
- MS Sans Serif
- CancelButton
- OKButton

### Edit Email Recipient List

**Purpose:** Add and Edit Email Recipient List
**Data Source:** Email Recipient List

**Input Fields:**
- Email Recipient → Email Recipient
- Email Function Name → Email Function Name
- Email Recipient ID → Email Recipient ID
- RecNum → =GetXofY(Forms![Frm Edit Email Recipient List])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Edit Proposal Status

**Purpose:** Edit Sales Brief Status
**Data Source:** Unbound

**Input Fields:**
- Proposal Status ID
- Proposal ID
- Proposal Lost Reason

**Actions:**
- MS Sans Serif
- CloseForm

### Edit Sales Brief Status

**Purpose:** Edit Sales Brief Status
**Data Source:** Unbound

**Input Fields:**
- Sales Brief Status ID
- Sales Brief ID

**Actions:**
- MS Sans Serif
- CloseForm

### Maintenance Menu

**Purpose:** Maintenance Menu
**Data Source:** Unbound

**Actions:**
- MS Sans Serif
- CloseForm
- BBBEEPillar
- ContractDuration
- ContractType
- Delivery Location
- EntityContracted
- LeadGeneratedMethod
- IndustryCharter
- DistributionModelType
- CandidatesSourcedFrom
- ClientTiers
- InvoiceDay
- ContactType
- LeadReportFrequency
- ProductsProposal
- SubProductsSales
- SalesBriefStatus
- SupplyChainRequirements
- EditPrincipals
- PRType
- InfoSessionType
- Country
- Language
- ChannelPartner
- PaidForDatabase
- Industry
- ProposalStatus
- FundingSolution
- DistributionModels
- ExternalServiceProviders
- GrowthStage
- Divisions
- FeasibilityStudyLength
- PillarsProposal
- TopPriorities
- WriterRoles
- SourcingAndSelection
- ProposalTypeofDocument
- OtherFrameworks
- FundingAmountAdministeredBy
- ImpactStatisticTypes
- ProductsSales
- EmailRecipientList
- ContractCurrency
- ExpectedPaymentFrequency
- ProposalLostReasons

### Opening Dialog

**Purpose:** Password Dialog
**Data Source:** Unbound

**Input Fields:**
- Password
- Username
- CurrentUser
- LEVEL
- Role
- Department

**Actions:**
- MS Sans Serif
- CancelButton

### Principal List

**Purpose:** Principal List
**Data Source:** Unbound

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- PrincipalList
- StrCriteria1
- SalesBriefList
- ProposalList

**Actions:**
- Tahoma
- AddPrincipaltoSalesBrief
- AddPrincipal
- CloseForm

### Product List Proposal

**Purpose:** Product List
**Data Source:** Unbound

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- ProductList
- DivisionList
- DistributionModelList

**Actions:**
- Tahoma
- AddProduct
- CloseForm

### Proposal List

**Purpose:** Proposals
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- CriteriaCombo1
- StrCriteria1
- ProposalList
- Filter1
- ProposalStatus
- NumberProposals

**Actions:**
- Calibri
- AddProposal
- ClearFilters
- ReportMenu
- MaintenanceFunction
- PrintProposal
- ReviseProposal
- CloseForm
- ChangePassword

### Report Menu Proposal

**Purpose:** Report Menu
**Data Source:** Unbound

**Actions:**
- MS Sans Serif
- CloseForm
- ExportTATToExcel
- ReportWriter

### Report Writer Dialog

**Purpose:** Report Writer Dialog
**Data Source:** Unbound

**Input Fields:**
- Calibri
- FieldsToInclude
- CriteriaCombo1
- StrCriteria1
- Filter1
- ProposalStatus

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton
- ClearFilters

### Reports Date Dialog

**Purpose:** Reports Date Dialog
**Data Source:** Unbound

**Input Fields:**
- StartDate

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Sales Brief List

**Purpose:** Arize Sales Brief
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- CriteriaCombo1
- StrCriteria1
- SalesBriefList
- Filter1
- SalesBriefStatus

**Actions:**
- Calibri
- AddSalesBrief
- ClearFilters
- ReportMenu
- MaintenanceFunction
- PrintSalesBrief
- ReviseSalesBrief
- CloseForm
- ChangePassword

### SubFrm Company Status History

**Purpose:** Entrepreneur Status History
**Data Source:** Entrepreneur Company Status History

**Input Fields:**
- Entrepreneur Company ID → Entrepreneur Company ID
- ID Number → ID Number
- Date Status Changed → Date Status Changed
- Company Status ID → Company Status ID
- Status Modified By → Status Modified By

**Actions:**
- MS Sans Serif

### SubFrm Product Distribution Models

**Purpose:** Product Distribution Models Proposal
**Data Source:** Product Distribution Models Proposal

**Input Fields:**
- Product Distribution Model ID → Product Distribution Model ID
- Distribution Model ID → Distribution Model ID
- Product ID → Product ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Product Divisions

**Purpose:** Product Divisions Proposal
**Data Source:** Product Divisions Proposal

**Input Fields:**
- Product Division ID → Product Division ID
- Division ID → Division ID
- Product ID → Product ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Appendices

**Purpose:** Proposal Appendices
**Data Source:** Proposal Appendices

**Input Fields:**
- Candidates Sourced From ID → Candidates Sourced From ID
- Proposal ID → Proposal ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Client Needs

**Purpose:** Proposal Client Needs
**Data Source:** Proposal Client Needs

**Input Fields:**
- Proposal Client Need ID → Proposal Client Need ID
- Proposal ID → Proposal ID
- Proposal Client Need → Proposal Client Need

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Commodities

**Purpose:** Proposal Commodities
**Data Source:** Proposal Commodities

**Input Fields:**
- Proposal Commodity ID → Proposal Commodity ID
- Proposal ID → Proposal ID
- Proposal Commodity → Proposal Commodity

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Divisions

**Purpose:** Proposal Delivery Regions
**Data Source:** Proposal Delivery Regions

**Input Fields:**
- Delivery Region ID → Delivery Region ID
- Proposal ID → Proposal ID
- Division ID → Division ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal External Service Providers

**Purpose:** Proposal External Service Providers
**Data Source:** Proposal External Service Providers

**Input Fields:**
- Candidates Sourced From ID → Candidates Sourced From ID
- Proposal External Service Provider → Proposal External Service Provider
- Proposal ID → Proposal ID
- Proposal External Service Provider ID → Proposal External Service Provider ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Feasibility Study

**Purpose:** Proposal Feasibility Study
**Data Source:** Proposal Feasibility Study

**Input Fields:**
- Candidates Sourced From ID → Candidates Sourced From ID
- Proposal Feasibility Study → Proposal Feasibility Study
- Proposal ID → Proposal ID
- Proposal Feasibility Study ID → Proposal Feasibility Study ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Funding Solution

**Purpose:** Proposal Funding Solution
**Data Source:** Proposal Funding Solution

**Input Fields:**
- Candidates Sourced From ID → Candidates Sourced From ID
- Proposal Funding Solution → Proposal Funding Solution
- Proposal ID → Proposal ID
- Proposal Funding Solution ID → Proposal Funding Solution ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Growth Stages

**Purpose:** Proposal Growth Stages
**Data Source:** Proposal Growth Stages

**Input Fields:**
- Proposal Growth Stage ID → Proposal Growth Stage ID
- Proposal ID → Proposal ID
- Proposal Growth Stage → Proposal Growth Stage

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Impact Statistics Types

**Purpose:** Proposal Impact Statistics Types
**Data Source:** Proposal Impact Statistics Types

**Input Fields:**
- Proposal Impact Statistic Type ID → Proposal Impact Statistic Type ID
- Proposal ID → Proposal ID
- Proposal Impact Statistic Type → Proposal Impact Statistic Type

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Non South African Regions

**Purpose:** Proposal Non SA Regions
**Data Source:** Proposal Non SA Regions

**Input Fields:**
- Candidates Sourced From ID → Candidates Sourced From ID
- Proposal ID → Proposal ID
- Proposal Non SA Regions ID → Proposal Non SA Regions ID
- Proposal Non SA Regions → Proposal Non SA Regions

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Other Solutions for Appendix

**Purpose:** Proposal Other Solutions for Appendix
**Data Source:** Proposal Other Solutions for Appendix

**Input Fields:**
- Candidates Sourced From ID → Candidates Sourced From ID
- Proposal ID → Proposal ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Pillars

**Purpose:** Proposal Pillars
**Data Source:** Proposal Pillars

**Input Fields:**
- Proposal Pillar ID → Proposal Pillar ID
- Proposal ID → Proposal ID
- Pillar ID → Pillar ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Products

**Purpose:** Product Principal Acquisition Process
**Data Source:** Proposal Products

**Input Fields:**
- Proposal ID → Proposal ID
- Proposal Product → =[Product ID].[Column](1)
- Proposal Products ID → Proposal Products ID
- Product ID → Product ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Sourcing and Selection

**Purpose:** Proposal Sourcing and Selection
**Data Source:** Proposal Sourcing and Selection

**Input Fields:**
- Candidates Sourced From ID → Candidates Sourced From ID
- Proposal Sourcing and Selection → Proposal Sourcing and Selection
- Proposal ID → Proposal ID
- Proposal Sourcing and Selection ID → Proposal Sourcing and Selection ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Stakeholders Other

**Purpose:** Proposal Stakeholders Other
**Data Source:** Proposal Stakeholders Other

**Input Fields:**
- Candidates Sourced From ID → Candidates Sourced From ID
- Proposal ID → Proposal ID
- Proposal Other Stakeholder ID → Proposal Other Stakeholder ID
- Proposal Other Stakeholder → Proposal Other Stakeholder

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Status History

**Purpose:** Sales Brief Status History
**Data Source:** Proposal Status History

**Input Fields:**
- Date Status Changed → Date Status Changed
- Proposal Status ID → Proposal Status ID
- Status Modified By → Status Modified By

**Actions:**
- MS Sans Serif

### SubFrm Proposal Time Tracking

**Purpose:** Proposal Who is Reading
**Data Source:** Proposal Time Tracking

**Input Fields:**
- Proposal Time Tracking ID → Proposal Time Tracking ID
- Proposal ID → Proposal ID
- Time Tracking Date → Time Tracking Date
- Time Tracking Time → Time Tracking Time
- Time Tracking Description → Time Tracking Description

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Top Priorities

**Purpose:** Proposal Top Priorities
**Data Source:** Proposal Top Priorities

**Input Fields:**
- Proposal Top Priority ID → Proposal Top Priority ID
- Proposal ID → Proposal ID
- Proposal Top Priority → Proposal Top Priority
- Proposal Top Priority Ranking → Proposal Top Priority Ranking

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Tried So Far

**Purpose:** Proposal Tried So Far
**Data Source:** Proposal Tried So Far

**Input Fields:**
- Proposal Tried So Far ID → Proposal Tried So Far ID
- Proposal ID → Proposal ID
- Proposal Tried So Far → Proposal Tried So Far

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Who Is Reading

**Purpose:** Proposal Who is Reading
**Data Source:** Proposal Who is Reading

**Input Fields:**
- Proposal Who is Reading ID → Proposal Who is Reading ID
- Proposal ID → Proposal ID
- Name → Name
- Role → Role
- Strategic Lens → Strategic Lens

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Proposal Writers

**Purpose:** Proposal Top Priorities
**Data Source:** Proposal Writers

**Input Fields:**
- Proposal Writers ID → Proposal Writers ID
- Proposal ID → Proposal ID
- Writer Role → Writer Role
- Writer Role Other → Writer Role Other
- Writer Name → Writer Name
- Writer Name Other → Writer Name Other

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Bookkeeping Process Description

**Purpose:** Sales Brief Finance Invoice Month
**Data Source:** Sales Brief Bookkeeping Process Description

**Input Fields:**
- Bookkeeping Process Description ID → Bookkeeping Process Description ID
- Sales Brief ID → Sales Brief ID
- Bookkeeping Process Description → Bookkeeping Process Description

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Contract Numbers

**Purpose:** Sales Brief Finance Invoice Month
**Data Source:** Sales Brief Contract Numbers

**Input Fields:**
- Sales Brief Contract Numbers ID → Sales Brief Contract Numbers ID
- Sales Brief ID → Sales Brief ID
- Contract Number → Contract Number

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Efficacy Non Standard Elements

**Purpose:** Sales Brief Finance Invoice Month
**Data Source:** Sales Brief Efficacy Non Standard Elements

**Input Fields:**
- Efficacy Non Standard Elements Description ID → Efficacy Non Standard Elements Description ID
- Sales Brief ID → Sales Brief ID
- Efficacy Non Standard Elements Description → Efficacy Non Standard Elements Description

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Extra Sponsor Elements

**Purpose:** Sales Brief Principal Contacts
**Data Source:** Sales Brief Extra Sponsor Elements

**Input Fields:**
- Sales Brief Extra Sponsor Elements ID → Sales Brief Extra Sponsor Elements ID
- Element Type → Element Type
- Sponsorship Amount → Sponsorship Amount
- Admin Fee → Admin Fee
- Number of Entrepreneurs → Number of Entrepreneurs
- Once Off Payment Date → Once Off Payment Date
- Sales Brief ID → Sales Brief ID
- BBBEE Pillar → BBBEE Pillar
- Frequency of Payments → Frequency of Payments
- Monthly Day of Month → Monthly Day of Month
- ... and 2 more

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Finance Distribution Model Type Fees

**Purpose:** Sales Brief Finance Distribution Model Type Fees
**Data Source:** Sales Brief Finance Distribution Model Type Fees

**Input Fields:**
- Sales Brief Finance Distribution Model Type Fee ID → Sales Brief Finance Distribution Model Type Fee ID
- Distribution Model Type ID → Distribution Model Type ID
- Sales Brief ID → Sales Brief ID
- Set-up Fee → Set-up Fee
- Management Fee → Management Fee
- Operational Expenses → Operational Expenses
- TotalDistModelFee → =IIf(IsNull([Set-up Fee]),0,[Set-up Fee])+IIf(IsNull([Management Fee]),0,[Manage
- Combo31 → =[Distribution Model Type ID].[Column](2)
- Text32 → =[Distribution Model Type ID].[Column](3)
- GrandTotalDistModelFee → =Sum(IIf(IsNull([Set-up Fee]),0,[Set-up Fee])+IIf(IsNull([Management Fee]),0,[Ma

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Finance Invoice Month

**Purpose:** Sales Brief Finance Invoice Month
**Data Source:** Sales Brief Finance Invoice Month

**Input Fields:**
- Sales Brief Finance Invoice Month ID → Sales Brief Finance Invoice Month ID
- Sales Brief Finance Invoice Month → Sales Brief Finance Invoice Month
- Sales Brief ID → Sales Brief ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Finance Special Payment Terms

**Purpose:** Sales Brief Finance Special Payment Terms
**Data Source:** Sales Brief Finance Special Payment Terms

**Input Fields:**
- Sales Brief ID → Sales Brief ID
- Sales Brief Special Payment Terms Item → Sales Brief Special Payment Terms Item
- Sales Brief Special Payment Terms ID → Sales Brief Special Payment Terms ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Guiding Deliverables Bespoke

**Purpose:** Sales Brief Finance Invoice Month
**Data Source:** Sales Brief Guiding Deliverables Bespoke

**Input Fields:**
- Sales Brief Guiding Deliverables Bespoke ID → Sales Brief Guiding Deliverables Bespoke ID
- Sales Brief ID → Sales Brief ID
- Sales Brief Guiding Deliverables Bespoke Item → Sales Brief Guiding Deliverables Bespoke Item

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Guiding Towards

**Purpose:** Sales Brief Guiding Towards
**Data Source:** Sales Brief Guiding Towards

**Input Fields:**
- Sales Brief Guiding Towards ID → Sales Brief Guiding Towards ID
- Sales Brief ID → Sales Brief ID
- Sales Brief Guiding Towards Item → Sales Brief Guiding Towards Item

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Learning Deliverables Bespoke

**Purpose:** Sales Brief Learning Deliverables Bespoke
**Data Source:** Sales Brief Learning Deliverables Bespoke

**Input Fields:**
- Sales Brief Learning Deliverables Bespoke ID → Sales Brief Learning Deliverables Bespoke ID
- Sales Brief ID → Sales Brief ID
- Sales Brief Learning Deliverables Bespoke Item → Sales Brief Learning Deliverables Bespoke Item

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Learning Guides Notified

**Purpose:** Sales Brief Learning Guides Notified
**Data Source:** Sales Brief Learning Guides Notified

**Input Fields:**
- Sales Brief Learning Guides Notified ID → Sales Brief Learning Guides Notified ID
- Sales Brief ID → Sales Brief ID
- Sales Brief Learning Guides Notified Item → Sales Brief Learning Guides Notified Item

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Marketing ED

**Purpose:** SubFrm Sales Brief Selection Marketing
**Data Source:** SELECT [Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID], [

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID
- Sales Brief ID → Sales Brief ID
- Principal Launch Budget → Principal Launch Budget
- PR Type → PR Type
- Info Session Type → Info Session Type
- Raizcorp Launch Budget → Raizcorp Launch Budget

### SubFrm Sales Brief Marketing SD

**Purpose:** SubFrm Sales Brief Selection Marketing
**Data Source:** SELECT [Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID], [

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID
- Sales Brief ID → Sales Brief ID
- PR Type → PR Type
- Info Session Type → Info Session Type
- Principal Launch Budget → Principal Launch Budget
- Raizcorp Launch Budget → Raizcorp Launch Budget

### SubFrm Sales Brief Marketing SED

**Purpose:** SubFrm Sales Brief Selection Marketing
**Data Source:** SELECT [Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID], [

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID
- Sales Brief ID → Sales Brief ID
- PR Type → PR Type
- Info Session Type → Info Session Type
- Principal Launch Budget → Principal Launch Budget
- Raizcorp Launch Budget → Raizcorp Launch Budget

### SubFrm Sales Brief Marketing SkD

**Purpose:** SubFrm Sales Brief Selection Marketing
**Data Source:** SELECT [Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID], [

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID
- Sales Brief ID → Sales Brief ID
- PR Type → PR Type
- Info Session Type → Info Session Type
- Principal Launch Budget → Principal Launch Budget
- Raizcorp Launch Budget → Raizcorp Launch Budget

### SubFrm Sales Brief Principal Contacts

**Purpose:** Sales Brief Principal Contacts
**Data Source:** Principals Sales Contacts

**Input Fields:**
- Principal Contact ID → Principal Contact ID
- Contact Type ID → Contact Type ID
- Principal ID → Principal ID
- Contact First Name → Contact First Name
- Contact Surname → Contact Surname
- Contact Position → Contact Position
- Contact Email → Contact Email
- Contact Phone → Contact Phone
- Contact Cell Phone → Contact Cell Phone
- VA Pack Addressee → VA Pack Addressee

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Principal Countries

**Purpose:** Principals Sales Countries
**Data Source:** Principals Sales Countries

**Input Fields:**
- Principal Country ID → Principal Country ID
- Principal ID → Principal ID
- Country ID → Country ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Principal Languages

**Purpose:** Principals Sales Languages
**Data Source:** Principals Sales Languages

**Input Fields:**
- Principal Language ID → Principal Language ID
- Principal ID → Principal ID
- Language → Language

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Principal Priorities

**Purpose:** Sales Brief Principal Priorities
**Data Source:** Sales Brief Principal Priorities

**Input Fields:**
- Principal Priorities ID → Principal Priorities ID
- Sales Brief ID → Sales Brief ID
- Principal Priority → Principal Priority

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Principal Referral Contacts

**Purpose:** Sales Brief Principal Referral Contacts
**Data Source:** Sales Brief Principal Referral Contacts

**Input Fields:**
- Principal Referral Contact ID → Principal Referral Contact ID
- Principal ID → Principal ID
- Principal Contact First Name → Principal Contact First Name
- Principal Contact Surname → Principal Contact Surname
- Principal Contact EOI Business Name → Principal Contact EOI Business Name
- Principal Contact Email → Principal Contact Email
- Principal Contact Telephone Number → Principal Contact Telephone Number

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Principal

**Purpose:** SubFrm Sales Brief Principal
**Data Source:** Principals Sales

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID
- Principal ID → Principal ID
- Principal → Principal
- Physical Address 1 → Physical Address 1
- Physical Address 2 → Physical Address 2
- Physical Address 3 → Physical Address 3
- Physical Address 4 → Physical Address 4
- ... and 5 more

### SubFrm Sales Brief SD Initiatives

**Purpose:** Sales Brief SD Initiatives
**Data Source:** Sales Brief SD Initiatives

**Input Fields:**
- Sales Brief SD Initiatives ID → Sales Brief SD Initiatives ID
- Sales Brief ID → Sales Brief ID
- Sales Brief SD Initiatives Item → Sales Brief SD Initiatives Item

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Selection Candidates Sourced From ED

**Purpose:** Sales Brief Selection Marketing Candidates Sourced From
**Data Source:** Sales Brief Selection Marketing Candidates Sourced From

**Input Fields:**
- Candidates Sourced From ID → Candidates Sourced From ID
- Candidates Sourced From → Candidates Sourced From
- Sales Brief ID → Sales Brief ID
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Selection Candidates Sourced From SD

**Purpose:** Sales Brief Selection Marketing Candidates Sourced From
**Data Source:** Sales Brief Selection Marketing Candidates Sourced From

**Input Fields:**
- Candidates Sourced From ID → Candidates Sourced From ID
- Candidates Sourced From → Candidates Sourced From
- Sales Brief ID → Sales Brief ID
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Selection Candidates Sourced From SED

**Purpose:** Sales Brief Selection Marketing Candidates Sourced From
**Data Source:** Sales Brief Selection Marketing Candidates Sourced From

**Input Fields:**
- Candidates Sourced From ID → Candidates Sourced From ID
- Candidates Sourced From → Candidates Sourced From
- Sales Brief ID → Sales Brief ID
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Selection Candidates Sourced From SkD

**Purpose:** Sales Brief Selection Marketing Candidates Sourced From
**Data Source:** Sales Brief Selection Marketing Candidates Sourced From

**Input Fields:**
- Candidates Sourced From ID → Candidates Sourced From ID
- Candidates Sourced From → Candidates Sourced From
- Sales Brief ID → Sales Brief ID
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Selection Client Supply Chain Req SD

**Purpose:** Sales Brief Selection Marketing Client Supply Chain Requirement
**Data Source:** Sales Brief Selection Marketing Client Supply Chain Requirement

**Input Fields:**
- Client Supply Chain Requirement ID → Client Supply Chain Requirement ID
- Sales Brief ID → Sales Brief ID
- Client Supply Chain Requirement → Client Supply Chain Requirement
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Selection Commodities ED

**Purpose:** Sales Brief Selection Marketing Selection Criteria
**Data Source:** Sales Brief Selection Marketing Commodities

**Input Fields:**
- Sales Brief Selection Marketing Commodity ID → Sales Brief Selection Marketing Commodity ID
- Sales Brief ID → Sales Brief ID
- Commodity → Commodity
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Selection Commodities SD

**Purpose:** Sales Brief Selection Marketing Selection Criteria
**Data Source:** Sales Brief Selection Marketing Commodities

**Input Fields:**
- Sales Brief Selection Marketing Commodity ID → Sales Brief Selection Marketing Commodity ID
- Sales Brief ID → Sales Brief ID
- Commodity → Commodity
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Selection ED

**Purpose:** SubFrm Sales Brief Selection Marketing
**Data Source:** SELECT [Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID], [

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID
- Sales Brief ID → Sales Brief ID
- BBBEE Pillar → BBBEE Pillar
- Minimum Companies Required → Minimum Companies Required
- Subsidised Assessment Amount → Subsidised Assessment Amount
- Cohort Ignition Qtr → Cohort Ignition Qtr
- Cohort Ignition Year → Cohort Ignition Year
- ... and 14 more

### SubFrm Sales Brief Selection Marketing Products

**Purpose:** Sales Brief Finance Product Fees
**Data Source:** Sales Brief Selection Marketing Products

**Input Fields:**
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID
- Product ID → Product ID
- Sales Brief ID → Sales Brief ID
- Sponsorship Amount → Sponsorship Amount
- Sales Brief Selection Marketing Products ID → Sales Brief Selection Marketing Products ID
- BBBEE Pillar → BBBEE Pillar
- GrandTotalProgrammeFee → =Sum([Sponsorship Amount])

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Selection SD

**Purpose:** SubFrm Sales Brief Selection Marketing
**Data Source:** SELECT [Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID], [

**Input Fields:**
- Calibri
- Calibri
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID
- Sales Brief ID → Sales Brief ID
- BBBEE Pillar → BBBEE Pillar
- Supply Chain Requirement → Supply Chain Requirement
- Cohort Ignition Qtr → Cohort Ignition Qtr
- Subsidised Assessment Amount → Subsidised Assessment Amount
- Cohort Ignition Year → Cohort Ignition Year
- Minimum Companies Required → Minimum Companies Required
- ... and 14 more

### SubFrm Sales Brief Selection SED

**Purpose:** SubFrm Sales Brief Selection Marketing
**Data Source:** SELECT [Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID], [

**Input Fields:**
- Calibri
- Calibri
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID
- Sales Brief ID → Sales Brief ID
- BBBEE Pillar → BBBEE Pillar
- Subsidised Assessment Amount → Subsidised Assessment Amount
- Cohort Ignition Qtr → Cohort Ignition Qtr
- Cohort Ignition Year → Cohort Ignition Year
- Minimum Companies Required → Minimum Companies Required
- Supporting Doc Affidavit (EME) → Supporting Doc Affidavit (EME)
- ... and 12 more

### SubFrm Sales Brief Selection Selection Criteria ED

**Purpose:** Sales Brief Selection Marketing Selection Criteria
**Data Source:** Sales Brief Selection Marketing Selection Criteria

**Input Fields:**
- Sales Brief Selection Marketing Selection Criteria ID → Sales Brief Selection Marketing Selection Criteria ID
- Sales Brief ID → Sales Brief ID
- Selection Criteria → Selection Criteria
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Selection Selection Criteria SD

**Purpose:** Sales Brief Selection Marketing Selection Criteria
**Data Source:** Sales Brief Selection Marketing Selection Criteria

**Input Fields:**
- Sales Brief Selection Marketing Selection Criteria ID → Sales Brief Selection Marketing Selection Criteria ID
- Sales Brief ID → Sales Brief ID
- Selection Criteria → Selection Criteria
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Selection Selection Criteria SED

**Purpose:** Sales Brief Selection Marketing Selection Criteria
**Data Source:** Sales Brief Selection Marketing Selection Criteria

**Input Fields:**
- Sales Brief Selection Marketing Selection Criteria ID → Sales Brief Selection Marketing Selection Criteria ID
- Sales Brief ID → Sales Brief ID
- Selection Criteria → Selection Criteria
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Selection Selection Criteria SkD

**Purpose:** Sales Brief Selection Marketing Selection Criteria
**Data Source:** Sales Brief Selection Marketing Selection Criteria

**Input Fields:**
- Sales Brief Selection Marketing Selection Criteria ID → Sales Brief Selection Marketing Selection Criteria ID
- Sales Brief ID → Sales Brief ID
- Selection Criteria → Selection Criteria
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Selection SkD

**Purpose:** SubFrm Sales Brief Selection Marketing
**Data Source:** SELECT [Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID], [

**Input Fields:**
- Calibri
- Calibri
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID
- Sales Brief ID → Sales Brief ID
- BBBEE Pillar → BBBEE Pillar
- Subsidised Assessment Amount → Subsidised Assessment Amount
- Cohort Ignition Qtr → Cohort Ignition Qtr
- Cohort Ignition Year → Cohort Ignition Year
- Minimum Companies Required → Minimum Companies Required
- Supporting Doc Affidavit (EME) → Supporting Doc Affidavit (EME)
- ... and 12 more

### SubFrm Sales Brief Selection Sourced From ED

**Purpose:** Sales Brief Selection Marketing Sourced From
**Data Source:** Sales Brief Selection Marketing Sourced From

**Input Fields:**
- Sales Brief Selection Marketing Companies Sourced From ID → Sales Brief Selection Marketing Companies Sourced From ID
- Delivery Location ID → Delivery Location ID
- Sales Brief ID → Sales Brief ID
- Delivery Location Other → Delivery Location Other
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Selection Sourced From SD

**Purpose:** Sales Brief Selection Marketing Sourced From
**Data Source:** Sales Brief Selection Marketing Sourced From

**Input Fields:**
- Sales Brief Selection Marketing Companies Sourced From ID → Sales Brief Selection Marketing Companies Sourced From ID
- Delivery Location ID → Delivery Location ID
- Sales Brief ID → Sales Brief ID
- Delivery Location Other → Delivery Location Other
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Selection Sourced From SED

**Purpose:** Sales Brief Selection Marketing Sourced From
**Data Source:** Sales Brief Selection Marketing Sourced From

**Input Fields:**
- Sales Brief Selection Marketing Companies Sourced From ID → Sales Brief Selection Marketing Companies Sourced From ID
- Delivery Location ID → Delivery Location ID
- Sales Brief ID → Sales Brief ID
- Delivery Location Other → Delivery Location Other
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Selection Sourced From SkD

**Purpose:** Sales Brief Selection Marketing Sourced From
**Data Source:** Sales Brief Selection Marketing Sourced From

**Input Fields:**
- Sales Brief Selection Marketing Companies Sourced From ID → Sales Brief Selection Marketing Companies Sourced From ID
- Delivery Location ID → Delivery Location ID
- Sales Brief ID → Sales Brief ID
- Delivery Location Other → Delivery Location Other
- Sales Brief Selection Marketing ID → Sales Brief Selection Marketing ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Sales Brief Status History

**Purpose:** Sales Brief Status History
**Data Source:** Sales Brief Status History

**Input Fields:**
- Date Status Changed → Date Status Changed
- Sales Brief Status ID → Sales Brief Status ID
- Status Modified By → Status Modified By

**Actions:**
- MS Sans Serif

### SubFrm Sales Brief Sub Products

**Purpose:** Sales Brief Sub Products
**Data Source:** Sales Brief Sub Products

**Input Fields:**
- Sales Brief Sub Product ID → Sales Brief Sub Product ID
- Sub Product ID → Sub Product ID
- Sales Brief ID → Sales Brief ID
- Sponsorship Amount → Sponsorship Amount
- BBBEE Pillar → BBBEE Pillar
- Number of Entrepreneurs → Number of Entrepreneurs
- Frequency → Frequency
- GrandTotalSubProgrammeFee → =Sum([Sponsorship Amount])

**Actions:**
- MS Sans Serif
- DeleteRec

### Reports

- **Calibri**: Sales Brief No Contract Number (Source: Qry Rpt Sales Brief Past In Progress No Contract Number)
- **Calibri**: Rpt Principal Project Information (Source: Qry Report Sales Brief)
- **Calibri**: SubRpt Sales Brief SD Initiatives (Source: Qry SubRpt Corhort Ignition Qty Year by Sales Brief)
- **Calibri**: SubRpt Principals Sales Contacts (Source: Qry SubRpt Principals Sales Contacts)
- **Calibri**: SubRpt Principals Sales Countries (Source: Qry SubRpt Principals Sales Countries)
- **Calibri**: SubRpt Principals Sales Languages (Source: Principals Sales Languages)
- **Calibri**: SubRpt Principals Sales (Source: Qry SubRpt Principals Sales)
- **Calibri**: SubRpt Sales Brief Bookkeeping Process Description (Source: Sales Brief Bookkeeping Process Description)
- **Calibri**: SubRpt Sales Brief Contract Numbers (Source: Sales Brief Contract Numbers)
- **Calibri**: SubRpt Sales Brief Efficacy Non Standard Elements (Source: Sales Brief Efficacy Non Standard Elements)
- **Calibri**: SubRpt Extra Sponsor Elements (Source: Qry SubRpt Extra Sponsor Elements)
- **Calibri**: SubRpt Finance Distribution Model Type Fees (Source: Qry SubRpt Finance Distribution Model Type Fees)
- **Calibri**: SubRpt Sales Brief Finance Invoice Month (Source: Sales Brief Finance Invoice Month)
- **Calibri**: SubRpt Finance Distribution Model Type Fees (Source: Qry SubRpt Finance Programme Fees)
- **Calibri**: SubRpt Sales Brief Finance Special Payment Terms (Source: Sales Brief Finance Special Payment Terms)
- **Calibri**: SubRpt Sales Brief Guiding Deliverables Bespoke (Source: Sales Brief Guiding Deliverables Bespoke)
- **Calibri**: SubRpt Sales Brief Guiding Towards (Source: Sales Brief Guiding Towards)
- **Calibri**: SubRpt Sales Brief Learning Deliverables Bespoke (Source: Sales Brief Learning Deliverables Bespoke)
- **Calibri**: SubRpt Sales Brief Learning Guides Notified (Source: Sales Brief Learning Guides Notified)
- **Calibri**: SubRpt Sales Brief Marketing ED (Source: SELECT [Qry SubRpt Sales Brief Marketing].[Sales Brief ID], [Qry SubRpt Sales Br)
- **Calibri**: SubRpt Sales Brief Marketing ED (Source: SELECT [Qry SubRpt Sales Brief Marketing].[Sales Brief ID], [Qry SubRpt Sales Br)
- **Calibri**: SubRpt Sales Brief Marketing SED (Source: SELECT [Qry SubRpt Sales Brief Marketing].[Sales Brief ID], [Qry SubRpt Sales Br)
- **Calibri**: SubRpt Sales Brief Marketing ED (Source: SELECT [Qry SubRpt Sales Brief Marketing].[Sales Brief ID], [Qry SubRpt Sales Br)
- **Calibri**: SubRpt Sales Brief Principal Priorities (Source: Sales Brief Principal Priorities)
- **Calibri**: SubRpt Sales Brief Status and Revision History (Source: Sales Brief Revision Edit History)
- **Calibri**: SubRpt Sales Brief SD Initiatives (Source: Sales Brief SD Initiatives)
- **Calibri**: SubRpt Sales Brief Marketing ED (Source: SELECT [Qry SubRpt Sales Brief Selection].[Sales Brief ID], [Qry SubRpt Sales Br)
- **Calibri**: SubRpt Sales Brief Selection Marketing Candidates Sourced From (Source: Sales Brief Selection Marketing Candidates Sourced From)
- **Calibri**: SubRpt Sales Brief Selection Marketing Client Supply Chain Requirement (Source: Sales Brief Selection Marketing Client Supply Chain Requirement)
- **Calibri**: SubRpt Sales Brief Selection Marketing Commodities (Source: Sales Brief Selection Marketing Commodities)
- **Calibri**: SubRpt Sales Brief Selection Marketing Selection Criteria (Source: Sales Brief Selection Marketing Selection Criteria)
- **Calibri**: SubRpt Sales Brief Selection Marketing Sourced From (Source: Qry SubRpt Sales Brief Selection Marketing Sourced From)
- **Calibri**: SubRpt Sales Brief Marketing ED (Source: SELECT [Qry SubRpt Sales Brief Selection].[Sales Brief ID], [Qry SubRpt Sales Br)
- **Calibri**: SubRpt Sales Brief Marketing ED (Source: SELECT [Qry SubRpt Sales Brief Selection].[Sales Brief ID], [Qry SubRpt Sales Br)
- **Calibri**: SubRpt Sales Brief Marketing ED (Source: SELECT [Qry SubRpt Sales Brief Selection].[Sales Brief ID], [Qry SubRpt Sales Br)
- **Calibri**: SubRpt Sales Brief Status and Revision History (Source: Qry SubRpt Sales Brief Status and Revision History)
- **Calibri**: SubRpt Extra Sponsor Elements (Source: Qry SubRpt Sub Products)
