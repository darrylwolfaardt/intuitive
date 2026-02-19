# Dependency Analysis

## Module Dependencies

### Form_Add and Edit Purple Panels
- External: ActDatabase

### Form_Change Password
- External: RecSet, ActDatabase

### Form_Change Rubric
- External: ActDatabase, RecSet, OldEviRecSet, OldRecSet, PPRecSet, EviRecSet, NewRecSet

### Form_Company List
- External: ProdRecSet, RubRecSet, ActDatabase, RecSet, TempRecSet, NewRecSet

### Form_Edit Purple Panel Convener Summary
- External: AllRecSet, ActDatabase, RecSet, StgRecSet, HistRecSet, QryDef, CompRecSet, PPRecSet, PanRecSet

### Form_Edit Purple Panelists Rubric Metric Scores
- External: RecSet, HistRecSet, ActDatabase

### Form_Edit Rubric Metrics Template
- External: RecSet, TempRecSet, ActDatabase

### Form_Opening Dialog
- External: RecSet, ActDatabase

### Form_Rubric List
- External: ActDatabase

### Form_SubFrm Metrics
- External: ActDatabase

### Form_SubFrm Purple Panelist Metric Scores
- External: RecSet, ActDatabase

### Form_SubFrm Purple Panelists
- External: ActDatabase

### Form_ZZZ Save Frm Edit Purple Panel Convener Summary
- External: AllRecSet, ActDatabase, RecSet, HistRecSet, CompRecSet

### Form_ZZZ Save Frm Edit Purple Panelists Rubric Metric Scores
- External: RecSet, HistRecSet, ActDatabase

### basRelink
- External: DBEngine, db, ws, fso

### Mod Send Outlook Message
- External: Session, Recipients, Attachments, objOutlook

### Mod Update Evidence
- External: EviRecSet, ScrRecSet, ActDatabase

### Mod Utilities
- External: ProdRecSet, RecSet, ActDatabase

## Table Usage

### Access
- Module: basRelink

### AllRecSet
- Module: Form_Edit Purple Panel Convener Summary
- Module: Form_ZZZ Save Frm Edit Purple Panel Convener Summary

### Ctr
- Module: Form_Company List

### DatabaseUsers
- Module: Form_Change Password
- Module: Form_Opening Dialog
- Module: Form_SubFrm DatabaseUsers Module Permissions
- Query: Qry Get Competent Purple Panelists
- Query: Qry Get Email Address COO
- Query: Qry Get Email Address Owned By
- Query: Qry Get Email Addresses Extra
- Query: Qry Get Email Addresses Purple Panelists
- Query: Qry Get Purple Panel Convener Name by Purple Panel
- Query: Qry SubRpt Panelists

### DatabaseUsers Module Permissions
- Form: SubFrm DatabaseUsers Module Permissions
- Query: Qry Get Competent Purple Panelists
- Query: Qry Get Email Address COO

### Delivery
- Module: Form_Company List

### Else
- Module: basRelink

### End
- Module: Form_Add and Edit Metrics
- Module: Form_Change Rubric
- Module: Form_Company List
- Module: Form_Edit Purple Panel Convener Summary
- Module: basRelink
- Module: Mod Update Evidence
- Module: Mod Utilities

### Entrepreneur
- Module: Form_Edit Purple Panel Convener Summary
- Module: Form_ZZZ Save Frm Edit Purple Panel Convener Summary

### Entrepreneurs
- Module: Form_Company List
- Module: Form_Edit Purple Panel Convener Summary
- Module: Form_Edit Purple Panelists Rubric Metric Scores
- Module: Form_ZZZ Save Frm Edit Purple Panel Convener Summary
- Module: Form_ZZZ Save Frm Edit Purple Panelists Rubric Metric Scores
- Query: Qry Get Recommended Product by Company

### HistRecSet
- Module: Form_Edit Purple Panel Convener Summary
- Module: Form_Edit Purple Panelists Rubric Metric Scores
- Module: Form_ZZZ Save Frm Edit Purple Panel Convener Summary
- Module: Form_ZZZ Save Frm Edit Purple Panelists Rubric Metric Scores

### If
- Module: Form_Edit Purple Panel Convener Summary
- Module: Form_ZZZ Save Frm Edit Purple Panel Convener Summary

### Metrics
- Module: Form_Add and Edit Metrics
- Module: Form_Edit Purple Panelists Rubric Metric Scores
- Module: Form_SubFrm Metrics
- Module: Form_SubFrm Purple Panelist Metric Scores
- Form: SubFrm Metric Description
- Query: JB Qry Compression Rubric
- Query: Qry Edit Purple Panelists Rubric Metric Scores
- Query: Qry Rubric Metric Templates List
- Query: Qry Rubric Metrics NOT in the List
- Query: Qry View Purple Panelists Rubric Metric Scores

### MsgBox
- Module: Form_Change Password

### OldEviRecSet
- Module: Form_Change Rubric

### Products
- Query: Qry Get Recommended Product by Company
- Query: SubQry Report Purple Panel Results

### Purple
- Module: Form_Add and Edit Purple Panel Extra Notification Users
- Module: Form_Add and Edit Purple Panels
- Module: Form_Change Rubric
- Module: Form_Company List
- Module: Form_Edit Purple Panel Convener Summary
- Module: Form_Edit Purple Panelists Rubric Metric Scores
- Module: Form_Rubric List
- Module: Form_SubFrm Purple Panel Developmental Areas Summary
- Module: Form_SubFrm Purple Panel Strengths Summary
- Module: Form_SubFrm Purple Panelist Developmental Areas
- Module: Form_SubFrm Purple Panelist Metric Scores
- Module: Form_SubFrm Purple Panelist Score Evidence
- Module: Form_SubFrm Purple Panelist Strengths
- Module: Form_SubFrm Purple Panelists
- Module: Form_SubFrm View Purple Panelist Score Evidence
- Module: Form_ZZZ Save Frm Edit Purple Panelists Rubric Metric Scores
- Module: Mod Utilities
- Query: Qry Edit Purple Panelists Main Form
- Query: Qry Edit Purple Panelists Rubric Metric Scores
- Query: Qry Get Developmental Areas by Purple Panel
- Query: Qry Get Email Addresses Extra
- Query: Qry Get Purple Panel Convener Name by Purple Panel
- Query: Qry Get Strengths by Purple Panel
- Query: Qry Get Unused Metrics by Purple Panelist
- Query: Qry Purple Panelist List
- Query: Qry SubRpt Panelists
- Query: Qry View Purple Panelists Rubric Metric Scores
- Query: SubQry Report Purple Panel Results

### Purple Panel Developmental Areas Summary
- Form: SubFrm Purple Panel Developmental Areas Summary

### Purple Panel Extra Notification Usernames
- Form: Add and Edit Purple Panel Extra Notification Users
- Query: Qry Get Email Addresses Extra

### Purple Panel Status Lookup
- Query: Qry Company List
- Query: SubQry Report Purple Panel Results

### Purple Panel Strengths Summary
- Form: SubFrm Purple Panel Strengths Summary

### Purple Panelist Developmental Areas
- Form: SubFrm Purple Panelist Developmental Areas
- Query: Qry Get Developmental Areas by Purple Panel

### Purple Panelist Strengths
- Form: SubFrm Purple Panelist Strengths
- Query: Qry Get Strengths by Purple Panel

### Purple Panelists
- Form: SubFrm Purple Panelists
- Query: Qry Edit Purple Panelists Main Form
- Query: Qry Get Developmental Areas by Purple Panel
- Query: Qry Get Email Addresses Purple Panelists
- Query: Qry Get Purple Panel Convener Name by Purple Panel
- Query: Qry Get Strengths by Purple Panel
- Query: Qry Purple Panelist List
- Query: Qry SubRpt Panelists
- Query: Qry View Purple Panelists Rubric Metric Scores

### Purple Panelists Evidence
- Form: SubFrm View Purple Panelist Score Evidence

### Purple Panelists Scores
- Query: Qry Edit Purple Panelists Rubric Metric Scores
- Query: Qry Get Unused Metrics by Purple Panelist
- Query: Qry View Purple Panelists Rubric Metric Scores

### Purple Panels
- Form: Add and Edit Purple Panels
- Form: Edit Purple Panel Convener Summary
- Form: ZZZ Save Frm Edit Purple Panel Convener Summary
- Query: Qry Company List
- Query: Qry Edit Purple Panelists Main Form
- Query: Qry Get Developmental Areas by Purple Panel
- Query: Qry Get Strengths by Purple Panel
- Query: SubQry Report Purple Panel Results

### Qry
- Module: Form_Add and Edit Purple Panels
- Module: Form_Change Rubric
- Module: Form_Company List
- Module: Form_Edit Purple Panel Convener Summary
- Module: Form_Edit Purple Panelists Rubric Metric Scores
- Module: Form_Rubric List
- Module: Form_SubFrm Metrics
- Module: Form_SubFrm Purple Panelist Metric Scores
- Module: Form_ZZZ Save Frm Edit Purple Panelists Rubric Metric Scores
- Module: Form_ZZZ Save SubFrm Purple Panelist Metric Scores
- Module: Mod Utilities
- Query: Qry Sum Total Scores by Purple Panelist

### Qry Edit Purple Panelists Main Form
- Form: Edit Purple Panelists Rubric Metric Scores
- Form: ZZZ Save Frm Edit Purple Panelists Rubric Metric Scores

### Qry Edit Purple Panelists Rubric Metric Scores
- Form: SubFrm Purple Panelist Metric Scores
- Form: ZZZ Save SubFrm Purple Panelist Metric Scores
- Query: Qry Sum Total Scores by Purple Panelist

### Qry Get Purple Panel Convener Name by Purple Panel
- Query: SubQry Report Purple Panel Results

### Qry Report Purple Panel Feedback to COO
- Report: Calibri

### Qry Report Purple Panel Results Successful
- Report: Calibri

### Qry Report Purple Panel Results Unsuccessful
- Report: Calibri

### Qry SubRpt Panelists
- Report: Calibri

### Qry View Purple Panelists Rubric Metric Scores
- Form: View Purple Panelists Rubric Metric Scores

### RecSet
- Module: Form_Change Rubric
- Module: Form_Company List
- Module: Form_Edit Purple Panel Convener Summary
- Module: Form_Edit Purple Panelists Rubric Metric Scores
- Module: Form_ZZZ Save Frm Edit Purple Panel Convener Summary
- Module: Form_ZZZ Save Frm Edit Purple Panelists Rubric Metric Scores

### RubRecSet
- Module: Form_Company List

### Rubric
- Module: Form_Change Rubric
- Module: Form_Company List
- Module: Form_Rubric List
- Module: Form_SubFrm Metrics
- Query: Qry Rubric Metric Templates List
- Query: SubQry Rubric Metrics NOT in the List

### Rubric Metric Templates
- Form: Edit Rubric Metric Weight
- Query: JB Qry Compression Rubric
- Query: Qry Edit Purple Panelists Rubric Metric Scores
- Query: Qry Get Unused Metrics by Purple Panelist
- Query: Qry Rubric Metric Templates List
- Query: Qry View Purple Panelists Rubric Metric Scores
- Query: SubQry Rubric Metrics NOT in the List

### Rubrics
- Module: Form_Rubric List
- Form: Add and Edit Rubrics
- Query: JB Qry Compression Rubric

### SELECT Metrics.[Metric ID], Metrics.Metric, Metrics.[Metric Description], Metric
- Form: SubFrm Metrics

### SELECT [Metric ID], [Metric], [Metric Description], [Default Metric], [Sort Order] FROM Metrics;
- Form: Add and Edit Metrics

### SELECT [Temp Purple Panelists Summary].[Panelist Number], [Temp Purple Panelists
- Form: SubFrm Display Purple Panelist Score and Summary Panelist 1
- Form: SubFrm Display Purple Panelist Score and Summary Panelist 2
- Form: SubFrm Display Purple Panelist Score and Summary Panelist 3

### SQL
- Module: basRelink

### StrCriteria
- Module: Form_Edit Purple Panel Convener Summary

### SubQry
- Query: Qry Report Purple Panel Feedback to COO
- Query: Qry Report Purple Panel Results Successful
- Query: Qry Report Purple Panel Results Unsuccessful
- Query: Qry Rubric Metrics NOT in the List

### SubQry Report Purple Panel Results
- Query: Qry Report Purple Panel Feedback to COO
- Query: Qry Report Purple Panel Results Successful
- Query: Qry Report Purple Panel Results Unsuccessful

### SubQry Rubric Metrics NOT in the List
- Query: Qry Rubric Metrics NOT in the List

### Temp
- Module: Form_Company List
- Module: Form_Edit Purple Panel Convener Summary
- Module: Form_Edit Rubric Metrics Template
- Module: Form_Rubric List

### Temp Individuals in a Company
- Query: Qry Report Purple Panel Feedback to COO
- Query: Qry Report Purple Panel Results Successful
- Query: Qry Report Purple Panel Results Unsuccessful

### Temp Purple Panelist Developmental Areas
- Form: SubFrm Temp Purple Panelist Developmental Areas

### Temp Purple Panelist Strengths
- Form: SubFrm Temp Purple Panelist Strengths

### Temp Rubric Metrics NOT in the List
- Form: SubFrm Rubric Metrics NOT in List

### TempRecSet
- Module: Form_Edit Rubric Metrics Template

### all
- Module: Form_SubFrm Metrics

### the
- Module: Form_Edit Purple Panel Convener Summary
- Module: Form_Rubric List
- Module: Form_ZZZ Save Frm Edit Purple Panel Convener Summary

### vwGIACompanyList
- Query: Qry Company List
- Query: Qry Get Email Address Owned By

### vwGIAEntrepreneurList
- Query: SubQry Report Purple Panel Results

### zstblODBC
- Module: basRelink

### zstblODBC_db
- Query: qryLinkODBC

### zstblODBC_tables
- Query: qryLinkODBC

