# Query: Qry Report Entrepreneur Summary by Principal Project

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- vwPurpleReportEntrepreneurSummary

## Columns Selected

- vwPurpleReportEntrepreneurSummary.[The Principal Project ID]
- vwPurpleReportEntrepreneurSummary.[The Product]
- vwPurpleReportEntrepreneurSummary.[Distribution Model]
- vwPurpleReportEntrepreneurSummary.[Delivery Location]
- vwPurpleReportEntrepreneurSummary.[Process Step]
- vwPurpleReportEntrepreneurSummary.[Step Number]
- Round(Sum([Weighted EP]),2)
- Count(vwPurpleReportEntrepreneurSummary.[Entrepreneur ID])

## Order By

vwPurpleReportEntrepreneurSummary.[Distribution Model], vwPurpleReportEntrepreneurSummary.[Delivery Location], vwPurpleReportEntrepreneurSummary.[Step Number]

## SQL

```sql
SELECT vwPurpleReportEntrepreneurSummary.[The Principal Project ID], vwPurpleReportEntrepreneurSummary.[The Product], vwPurpleReportEntrepreneurSummary.[Distribution Model], vwPurpleReportEntrepreneurSummary.[Delivery Location], vwPurpleReportEntrepreneurSummary.[Process Step], vwPurpleReportEntrepreneurSummary.[Step Number], Round(Sum([Weighted EP]),2), Count(vwPurpleReportEntrepreneurSummary.[Entrepreneur ID]) FROM [vwPurpleReportEntrepreneurSummary]
```
