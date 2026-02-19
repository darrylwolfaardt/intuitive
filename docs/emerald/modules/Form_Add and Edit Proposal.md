# Module: Form_Add and Edit Proposal

**Type:** Form  
**Lines of Code:** 2321  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Proposal.txt`

## Dependencies

**Module Dependencies:**
- Actdatabase
- RecSet

**Tables Accessed:**
- Principals
- End
- Proposal
- RecSet
- Qry

**Forms Referenced:**
- Frm

## Procedures

### DisplayCountryInfo

**Type:** Public Sub  
**Lines:** 115  

**Calls:** DisplayCountryInfo, OpenRecordset

**Complexity Notes:**
- ⚠️ High branching (12 If statements)
- ⚠️ Large procedure (115 lines)

### Access_to_Market_Info_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Access_to_Market_Info_AfterUpdate, WriteProposalRevisionHistoryRecord

### Access_to_Market_Info_Included_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Access_to_Market_Info_Included_AfterUpdate, WriteProposalRevisionHistoryRecord

### AddPrincipal_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** AddPrincipal_Click

### AddRegion_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** AddRegion_Click

### Anticipated_Spend_Date_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Anticipated_Spend_Date_AfterUpdate, WriteProposalRevisionHistoryRecord

### BBBEE_Section_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** BBBEE_Section_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### BBBEE_Section_Included_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** BBBEE_Section_Included_AfterUpdate, WriteProposalRevisionHistoryRecord

### BDS_Amount_AfterUpdate

**Type:** Private Sub  
**Lines:** 15  

**Calls:** BDS_Amount_AfterUpdate, WriteProposalRevisionHistoryRecord

### BDS_Funding_split_AfterUpdate

**Type:** Private Sub  
**Lines:** 46  

**Calls:** BDS_Funding_split_AfterUpdate, WriteProposalRevisionHistoryRecord

### Budget_Amount_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Budget_Amount_AfterUpdate

### Budget_Type_AfterUpdate

**Type:** Private Sub  
**Lines:** 8  

**Calls:** Budget_Type_AfterUpdate, WriteProposalRevisionHistoryRecord

### CEO_Needs_to_be_Consulted_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** CEO_Needs_to_be_Consulted_AfterUpdate, WriteProposalRevisionHistoryRecord

### Changes_to_Monitoring_and_Reporting_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Changes_to_Monitoring_and_Reporting_AfterUpdate

### Changes_to_Monitoring_and_Reporting_Included_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Changes_to_Monitoring_and_Reporting_Included_AfterUpdate, WriteProposalRevisionHistoryRecord

### Client_Pay_EP_Committment_Fee_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Client_Pay_EP_Committment_Fee_AfterUpdate

### Client_Tender_Brief_Meeting_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Client_Tender_Brief_Meeting_AfterUpdate, WriteProposalRevisionHistoryRecord

### Client_Tender_Brief_Meeting_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Client_Tender_Brief_Meeting_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Client_Tender_Brief_Meeting_Date_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Client_Tender_Brief_Meeting_Date_AfterUpdate, WriteProposalRevisionHistoryRecord

### Client_Tender_Brief_Meeting_Time_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Client_Tender_Brief_Meeting_Time_AfterUpdate, WriteProposalRevisionHistoryRecord

### Client_Tender_Brief_Meeting_Venue_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Client_Tender_Brief_Meeting_Venue_AfterUpdate, WriteProposalRevisionHistoryRecord

### ExternalProvidersBlank

**Type:** Private Function  
**Lines:** 22  
**Returns:** Boolean  

**Calls:** OpenRecordset, ExternalProvidersBlank

### ExternalProvidersOther

**Type:** Private Function  
**Lines:** 22  
**Returns:** Boolean  

**Calls:** ExternalProvidersOther, OpenRecordset

### FeasibilityStudyRequiredBlank

**Type:** Private Function  
**Lines:** 22  
**Returns:** Boolean  

**Calls:** OpenRecordset, FeasibilityStudyRequiredBlank

### FundingSolutionBlank

**Type:** Private Function  
**Lines:** 22  
**Returns:** Boolean  

**Calls:** FundingSolutionBlank, OpenRecordset

### FundingSolutionOther

**Type:** Private Function  
**Lines:** 22  
**Returns:** Boolean  

**Calls:** FundingSolutionOther, OpenRecordset

### OtherAppendixSolutionsBlank

**Type:** Private Function  
**Lines:** 22  
**Returns:** Boolean  

**Calls:** OpenRecordset, OtherAppendixSolutionsBlank

### AppendixSolutionsOther

**Type:** Private Function  
**Lines:** 22  
**Returns:** Boolean  

**Calls:** OpenRecordset, AppendixSolutionsOther

### ImpactStatisticsTypeBlank

**Type:** Private Function  
**Lines:** 22  
**Returns:** Boolean  

**Calls:** ImpactStatisticsTypeBlank, OpenRecordset

### CloseFOrm_Click

**Type:** Private Sub  
**Lines:** 111  

**Calls:** CloseFOrm_Click

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (44 If statements)
- ⚠️ Large procedure (111 lines)

### Commercial_Buyer_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Commercial_Buyer_AfterUpdate, WriteProposalRevisionHistoryRecord

### Commercial_Buyer_Engaged_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Commercial_Buyer_Engaged_AfterUpdate, WriteProposalRevisionHistoryRecord

### Contract_Duration_AfterUpdate

**Type:** Private Sub  
**Lines:** 10  

**Calls:** Contract_Duration_AfterUpdate, WriteProposalRevisionHistoryRecord

### Contract_Duration_Other_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Contract_Duration_Other_AfterUpdate, WriteProposalRevisionHistoryRecord

### Contract_Type_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Contract_Type_AfterUpdate

### COO_Needs_to_be_Consulted_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** COO_Needs_to_be_Consulted_AfterUpdate, WriteProposalRevisionHistoryRecord

### Delivery_Region_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Delivery_Region_Comments_AfterUpdate

### DeliveryRegionsList_DblClick

**Type:** Private Sub  
**Lines:** 5  
**Parameters:** `Cancel As Integer`  

**Calls:** DeliveryRegionsList_DblClick

### DeliveryRegionsList_KeyDown

**Type:** Private Sub  
**Lines:** 15  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** DeliveryRegionsList_KeyDown

### Eastern_Cape_Areas_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Eastern_Cape_Areas_Impacted_AfterUpdate, WriteProposalRevisionHistoryRecord

### Eastern_Cape_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Eastern_Cape_Impacted_AfterUpdate, WriteProposalRevisionHistoryRecord

### EditProposalProducts_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** EditProposalProducts_Click

### EditViewStatus_Click

**Type:** Private Sub  
**Lines:** 8  

**Calls:** EditViewStatus_Click

### Email_Submission_Address_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Email_Submission_Address_AfterUpdate, WriteProposalRevisionHistoryRecord

### Email_Submission_AfterUpdate

**Type:** Private Sub  
**Lines:** 15  

**Calls:** WriteProposalRevisionHistoryRecord, Email_Submission_AfterUpdate

### Email_Submission_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Email_Submission_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Email_Submission_Number_Copies_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Email_Submission_Number_Copies_AfterUpdate, WriteProposalRevisionHistoryRecord

### Email_Submit_a_Bid_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Email_Submit_a_Bid_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Email_Submit_a_Bid_Sent_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** WriteProposalRevisionHistoryRecord, Email_Submit_a_Bid_Sent_AfterUpdate

### Entity_Contracted_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Entity_Contracted_AfterUpdate, WriteProposalRevisionHistoryRecord

### Entrepreneur_Stipend_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Entrepreneur_Stipend_AfterUpdate, WriteProposalRevisionHistoryRecord

### Entrepreneur_Stipend_Included_AfterUpdate

**Type:** Private Sub  
**Lines:** 15  

**Calls:** Entrepreneur_Stipend_Included_AfterUpdate, WriteProposalRevisionHistoryRecord

### EP_Success_Stories_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** EP_Success_Stories_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### EP_Success_Stories_Needed_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** EP_Success_Stories_Needed_AfterUpdate, WriteProposalRevisionHistoryRecord

### External_Service_Providers_Included_AfterUpdate

**Type:** Private Sub  
**Lines:** 13  

**Calls:** External_Service_Providers_Included_AfterUpdate, WriteProposalRevisionHistoryRecord

### External_Service_Providers_Other_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** External_Service_Providers_Other_AfterUpdate, WriteProposalRevisionHistoryRecord

### Feasibility_Study_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Feasibility_Study_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Feasibility_Study_Required_AfterUpdate

**Type:** Private Sub  
**Lines:** 13  

**Calls:** WriteProposalRevisionHistoryRecord, Feasibility_Study_Required_AfterUpdate

### Form_AfterInsert

**Type:** Private Sub  
**Lines:** 18  

**Calls:** Fields, Form_AfterInsert, OpenRecordset

### Form_BeforeInsert

**Type:** Private Sub  
**Lines:** 7  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_BeforeInsert

### Form_BeforeUpdate

**Type:** Private Sub  
**Lines:** 4  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_BeforeUpdate

### Form_Close

**Type:** Private Sub  
**Lines:** 5  

**Calls:** IsLoaded, Form_Close

### Form_Open

**Type:** Private Sub  
**Lines:** 392  
**Parameters:** `Cancel As Integer`  

**Calls:** Forms, Form_Open, Fields, Column, OpenRecordset

**Complexity Notes:**
- ⚠️ High branching (50 If statements)
- ⚠️ Large procedure (392 lines)

### Free_State_Areas_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Free_State_Areas_Impacted_AfterUpdate, WriteProposalRevisionHistoryRecord

### Free_State_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Free_State_Impacted_AfterUpdate, WriteProposalRevisionHistoryRecord

### Funding_Amount_Administered_By_AfterUpdate

**Type:** Private Sub  
**Lines:** 21  

**Calls:** Funding_Amount_Administered_By_AfterUpdate, WriteProposalRevisionHistoryRecord

### Funding_Amount_Administered_By_Other_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Funding_Amount_Administered_By_Other_AfterUpdate

### Funding_Amount_AfterUpdate

**Type:** Private Sub  
**Lines:** 15  

**Calls:** WriteProposalRevisionHistoryRecord, Funding_Amount_AfterUpdate

### Funding_Amount_Includes_Admin_Fee_AfterUpdate

**Type:** Private Sub  
**Lines:** 13  

**Calls:** WriteProposalRevisionHistoryRecord, Funding_Amount_Includes_Admin_Fee_AfterUpdate

### Funding_Solution_Other_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Funding_Solution_Other_AfterUpdate, WriteProposalRevisionHistoryRecord

### Gauteng_Areas_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Gauteng_Areas_Impacted_AfterUpdate, WriteProposalRevisionHistoryRecord

### Gauteng_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** WriteProposalRevisionHistoryRecord, Gauteng_Impacted_AfterUpdate

### Growth_Stage_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Growth_Stage_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Impact_Guarantee_Applies_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Impact_Guarantee_Applies_AfterUpdate, WriteProposalRevisionHistoryRecord

### Impact_Statistics_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Impact_Statistics_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Impact_Statistics_Needed_AfterUpdate

**Type:** Private Sub  
**Lines:** 13  

**Calls:** Impact_Statistics_Needed_AfterUpdate, WriteProposalRevisionHistoryRecord

### Include_PR_and_Marketing_Offerings_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Include_PR_and_Marketing_Offerings_AfterUpdate, WriteProposalRevisionHistoryRecord

### Include_PR_and_Marketing_Offerings_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Include_PR_and_Marketing_Offerings_Comments_AfterUpdate

### Include_SD_Manager_Offerings_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Include_SD_Manager_Offerings_AfterUpdate, WriteProposalRevisionHistoryRecord

### Include_SD_Manager_Offerings_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Include_SD_Manager_Offerings_Comments_AfterUpdate

### Infographic_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Infographic_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Infographic_Needed_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Infographic_Needed_AfterUpdate, WriteProposalRevisionHistoryRecord

### Intention_Submit_Deadline_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Intention_Submit_Deadline_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Intention_Submit_Deadline_Exists_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** WriteProposalRevisionHistoryRecord, Intention_Submit_Deadline_Exists_AfterUpdate

### Intention_Submit_Deadline_Sent_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Intention_Submit_Deadline_Sent_AfterUpdate, WriteProposalRevisionHistoryRecord

### Key_Account_Manager_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Key_Account_Manager_AfterUpdate, WriteProposalRevisionHistoryRecord

### KwaZulu_Natal_Areas_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** KwaZulu_Natal_Areas_Impacted_AfterUpdate, WriteProposalRevisionHistoryRecord

### KwaZulu_Natal_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** KwaZulu_Natal_Impacted_AfterUpdate, WriteProposalRevisionHistoryRecord

### Limpopo_Areas_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Limpopo_Areas_Impacted_AfterUpdate

### Limpopo_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Limpopo_Impacted_AfterUpdate, WriteProposalRevisionHistoryRecord

### Marketing_Manager_Needs_to_be_Consulted_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Marketing_Manager_Needs_to_be_Consulted_AfterUpdate, WriteProposalRevisionHistoryRecord

### Mpumalanga_Areas_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Mpumalanga_Areas_Impacted_AfterUpdate, WriteProposalRevisionHistoryRecord

### Mpumalanga_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Mpumalanga_Impacted_AfterUpdate, WriteProposalRevisionHistoryRecord

### New_Product_or_Recipe_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** New_Product_or_Recipe_AfterUpdate, WriteProposalRevisionHistoryRecord

### New_Product_or_Recipe_Required_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** New_Product_or_Recipe_Required_AfterUpdate, WriteProposalRevisionHistoryRecord

### Northern_Cape_Areas_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Northern_Cape_Areas_Impacted_AfterUpdate, WriteProposalRevisionHistoryRecord

### Northern_Cape_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Northern_Cape_Impacted_AfterUpdate, WriteProposalRevisionHistoryRecord

### Northwest_Areas_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Northwest_Areas_Impacted_AfterUpdate

### Northwest_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Northwest_Impacted_AfterUpdate, WriteProposalRevisionHistoryRecord

### NotifyTeam_Click

**Type:** Private Sub  
**Lines:** 44  

**Calls:** NotifyTeam_Click, SendOutlookMessage, Fields, Chr, Column, OpenRecordset

**Complexity Notes:**
- ⚠️ High branching (6 If statements)

### Opportunity_Owner_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Opportunity_Owner_AfterUpdate, WriteProposalRevisionHistoryRecord

### OpportunityOwnerWillWrite_Click

**Type:** Private Sub  
**Lines:** 8  

**Calls:** OpportunityOwnerWillWrite_Click

### Other_Custom_Aspects_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Other_Custom_Aspects_Comments_AfterUpdate

### Other_Custom_Aspects_Needed_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** WriteProposalRevisionHistoryRecord, Other_Custom_Aspects_Needed_AfterUpdate

### Other_Frameworks_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Other_Frameworks_AfterUpdate, WriteProposalRevisionHistoryRecord

### Other_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Other_Impacted_AfterUpdate, WriteProposalRevisionHistoryRecord

### Other_Impacted_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Other_Impacted_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Other_Solutions_for_Appendix_Needed_AfterUpdate

**Type:** Private Sub  
**Lines:** 13  

**Calls:** Other_Solutions_for_Appendix_Needed_AfterUpdate, WriteProposalRevisionHistoryRecord

### Outstanding_Queries_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Outstanding_Queries_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Outstanding_Queries_Remaining_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Outstanding_Queries_Remaining_AfterUpdate, WriteProposalRevisionHistoryRecord

### Photographs_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Photographs_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Photographs_Needed_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Photographs_Needed_AfterUpdate, WriteProposalRevisionHistoryRecord

### Physical_Submission_Address_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Physical_Submission_Address_AfterUpdate, WriteProposalRevisionHistoryRecord

### Physical_Submission_AfterUpdate

**Type:** Private Sub  
**Lines:** 15  

**Calls:** Physical_Submission_AfterUpdate, WriteProposalRevisionHistoryRecord

### Physical_Submission_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Physical_Submission_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Physical_Submission_Number_Copies_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Physical_Submission_Number_Copies_AfterUpdate, WriteProposalRevisionHistoryRecord

### Prequalification_Criteria_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** WriteProposalRevisionHistoryRecord, Prequalification_Criteria_AfterUpdate

### Prequalification_Unknown_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Prequalification_Unknown_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Project_Delivery_Timeline_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Project_Delivery_Timeline_Comments_AfterUpdate

### Project_Delivery_Timeline_Included_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** WriteProposalRevisionHistoryRecord, Project_Delivery_Timeline_Included_AfterUpdate

### Proposal_Brief_Completed_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Proposal_Brief_Completed_AfterUpdate, WriteProposalRevisionHistoryRecord

### Proposal_Date_Submitted_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Proposal_Date_Submitted_AfterUpdate, WriteProposalRevisionHistoryRecord

### Proposal_Drive_Location_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Proposal_Drive_Location_AfterUpdate, WriteProposalRevisionHistoryRecord

### Proposal_Due_Date_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Proposal_Due_Date_AfterUpdate, WriteProposalRevisionHistoryRecord

### Proposal_Pricing_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Proposal_Pricing_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Proposal_Pricing_Included_AfterUpdate

**Type:** Private Sub  
**Lines:** 13  

**Calls:** Proposal_Pricing_Included_AfterUpdate, WriteProposalRevisionHistoryRecord

### Proposal_Proofread_and_QC_Complete_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Proposal_Proofread_and_QC_Complete_AfterUpdate, WriteProposalRevisionHistoryRecord

### Proposal_Submission_Type_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Proposal_Submission_Type_AfterUpdate

### Proposal_Turnaround_Time_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Proposal_Turnaround_Time_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Proposal_Type_of_Document_ID_AfterUpdate

**Type:** Private Sub  
**Lines:** 61  

**Calls:** OpenRecordset, Proposal_Type_of_Document_ID_AfterUpdate, Fields, Column, WriteProposalRevisionHistoryRecord

### Proposal_Type_of_Document_ID_B_AfterUpdate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** Proposal_Type_of_Document_ID_B_AfterUpdate

### ProposalDeptWillWrite_Click

**Type:** Private Sub  
**Lines:** 8  

**Calls:** ProposalDeptWillWrite_Click

### Prosperator_Opportunity_Originated_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Prosperator_Opportunity_Originated_AfterUpdate

### Raizcorp_Admin_Fee_Percentage_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Raizcorp_Admin_Fee_Percentage_AfterUpdate

### Raizcorp_Person_Attending_Brief_Meeting_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Raizcorp_Person_Attending_Brief_Meeting_AfterUpdate, WriteProposalRevisionHistoryRecord

### Replacement_Guarantee_Applies_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Replacement_Guarantee_Applies_AfterUpdate, WriteProposalRevisionHistoryRecord

### S2S_Role_Required_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** WriteProposalRevisionHistoryRecord, S2S_Role_Required_AfterUpdate

### S2S_Role_Required_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** S2S_Role_Required_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Selection_Process_Modifications_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Selection_Process_Modifications_AfterUpdate, WriteProposalRevisionHistoryRecord

### Selection_Process_Modifications_Needed_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Selection_Process_Modifications_Needed_AfterUpdate, WriteProposalRevisionHistoryRecord

### Showcase_Previous_Experience_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Showcase_Previous_Experience_AfterUpdate, WriteProposalRevisionHistoryRecord

### Showcase_Previous_Experience_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Showcase_Previous_Experience_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Specific_Number_of_Entrepreneurs_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Specific_Number_of_Entrepreneurs_AfterUpdate, WriteProposalRevisionHistoryRecord

### Specific_Number_of_Entrepreneurs_Required_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Specific_Number_of_Entrepreneurs_Required_AfterUpdate, WriteProposalRevisionHistoryRecord

### SubFrm_Proposal_Appendices_Enter

**Type:** Private Sub  
**Lines:** 3  

**Calls:** SubFrm_Proposal_Appendices_Enter

### SubFrm_Proposal_Client_Needs_Enter

**Type:** Private Sub  
**Lines:** 3  

**Calls:** SubFrm_Proposal_Client_Needs_Enter

### SubFrm_Proposal_Commodities_Enter

**Type:** Private Sub  
**Lines:** 3  

**Calls:** SubFrm_Proposal_Commodities_Enter

### SubFrm_Proposal_External_Service_Providers_Enter

**Type:** Private Sub  
**Lines:** 3  

**Calls:** SubFrm_Proposal_External_Service_Providers_Enter

### SubFrm_Proposal_Feasibility_Study_Enter

**Type:** Private Sub  
**Lines:** 3  

**Calls:** SubFrm_Proposal_Feasibility_Study_Enter

### SubFrm_Proposal_Funding_Solution_Enter

**Type:** Private Sub  
**Lines:** 3  

**Calls:** SubFrm_Proposal_Funding_Solution_Enter

### SubFrm_Proposal_Growth_Stages_Enter

**Type:** Private Sub  
**Lines:** 3  

**Calls:** SubFrm_Proposal_Growth_Stages_Enter

### SubFrm_Proposal_Other_Solutions_for_Appendix_Enter

**Type:** Private Sub  
**Lines:** 3  

**Calls:** SubFrm_Proposal_Other_Solutions_for_Appendix_Enter

### SubFrm_Proposal_Pillars_Enter

**Type:** Private Sub  
**Lines:** 3  

**Calls:** SubFrm_Proposal_Pillars_Enter

### SubFrm_Proposal_Sourcing_and_Selection_Enter

**Type:** Private Sub  
**Lines:** 3  

**Calls:** SubFrm_Proposal_Sourcing_and_Selection_Enter

### SubFrm_Proposal_Top_Priorities_Enter

**Type:** Private Sub  
**Lines:** 3  

**Calls:** SubFrm_Proposal_Top_Priorities_Enter

### SubFrm_Proposal_Tried_So_Far_Enter

**Type:** Private Sub  
**Lines:** 3  

**Calls:** SubFrm_Proposal_Tried_So_Far_Enter

### SubFrm_Proposal_Who_Is_Reading_Enter

**Type:** Private Sub  
**Lines:** 3  

**Calls:** SubFrm_Proposal_Who_Is_Reading_Enter

### Technical_Buyer_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Technical_Buyer_AfterUpdate, WriteProposalRevisionHistoryRecord

### Technical_Buyer_Engaged_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Technical_Buyer_Engaged_AfterUpdate, WriteProposalRevisionHistoryRecord

### Technical_Queries_Deadline_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Technical_Queries_Deadline_AfterUpdate, WriteProposalRevisionHistoryRecord

### Technical_Queries_Deadline_Exists_AfterUpdate

**Type:** Private Sub  
**Lines:** 19  

**Calls:** Technical_Queries_Deadline_Exists_AfterUpdate, WriteProposalRevisionHistoryRecord

### Technical_Queries_Deadline_How_Send_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Technical_Queries_Deadline_How_Send_AfterUpdate

### Technical_Queries_Deadline_Raizcorp_Staff_Liaise_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Technical_Queries_Deadline_Raizcorp_Staff_Liaise_AfterUpdate, WriteProposalRevisionHistoryRecord

### Technical_Queries_to_be_Sent_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Technical_Queries_to_be_Sent_AfterUpdate

### Tender_Closing_Date_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Tender_Closing_Date_AfterUpdate, WriteProposalRevisionHistoryRecord

### Tender_Competitors_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Tender_Competitors_AfterUpdate

### Tender_Contract_Number_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Tender_Contract_Number_AfterUpdate, WriteProposalRevisionHistoryRecord

### Tender_Contract_TC_Exists_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Tender_Contract_TC_Exists_AfterUpdate

### Tender_Contract_TC_Given_FD_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Tender_Contract_TC_Given_FD_AfterUpdate, WriteProposalRevisionHistoryRecord

### Tender_Duration_of_Contract_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Tender_Duration_of_Contract_AfterUpdate, WriteProposalRevisionHistoryRecord

### Tender_Evaluation_Info_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Tender_Evaluation_Info_AfterUpdate, WriteProposalRevisionHistoryRecord

### Tender_Pricing_Format_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Tender_Pricing_Format_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Tender_Pricing_Format_Exists_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Tender_Pricing_Format_Exists_AfterUpdate, WriteProposalRevisionHistoryRecord

### Tender_Project_Plan_Created_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Tender_Project_Plan_Created_AfterUpdate, WriteProposalRevisionHistoryRecord

### Tender_Project_Title_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Tender_Project_Title_AfterUpdate

### Tender_Sourcing_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Tender_Sourcing_AfterUpdate, WriteProposalRevisionHistoryRecord

### Tender_Validity_Period_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Tender_Validity_Period_AfterUpdate, WriteProposalRevisionHistoryRecord

### Website_Submission_AfterUpdate

**Type:** Private Sub  
**Lines:** 13  

**Calls:** Website_Submission_AfterUpdate, WriteProposalRevisionHistoryRecord

### Website_Submission_Comments_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Website_Submission_Comments_AfterUpdate, WriteProposalRevisionHistoryRecord

### Website_Submission_Login_Details_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Website_Submission_Login_Details_AfterUpdate, WriteProposalRevisionHistoryRecord

### Western_Cape_Areas_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** WriteProposalRevisionHistoryRecord, Western_Cape_Areas_Impacted_AfterUpdate

### Western_Cape_Impacted_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** Western_Cape_Impacted_AfterUpdate, WriteProposalRevisionHistoryRecord

### White_Label_Product_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** White_Label_Product_AfterUpdate, WriteProposalRevisionHistoryRecord

### White_Label_Product_Needed_AfterUpdate

**Type:** Private Sub  
**Lines:** 11  

**Calls:** WriteProposalRevisionHistoryRecord, White_Label_Product_Needed_AfterUpdate

### Who_Will_Sign_Off_AfterUpdate

**Type:** Private Sub  
**Lines:** 5  

**Calls:** Who_Will_Sign_Off_AfterUpdate, WriteProposalRevisionHistoryRecord

