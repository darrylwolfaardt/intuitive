# Query: Qry SubRpt Sales Brief Selection

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Sales Brief Selection Marketing
- Sales

## Columns Selected

- [Sales Brief Selection Marketing].[Sales Brief ID]
- [Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID]
- [Sales Brief Selection Marketing].[BBBEE Pillar]
- [Sales Brief Selection Marketing].[Minimum Companies Required]
- IIf([Principal Approve Candidate Leads]=1,\
- IIf([Principal Approve Candidate]=1,\
- IIf([Principal Subsidise Assessment Fee]=1,\
- [Sales Brief Selection Marketing].[Subsidised Assessment Amount]
- IIf(Not IsNull([Cohort Ignition Qtr]),[Cohort Ignition Qtr] & \
- IIf([Supporting Doc Affidavit (EME)]=True,\
- [Sales Brief Selection Marketing].[Supply Chain Requirement]

## Where Clause

```
((([Sales Brief Selection Marketing].[Minimum Companies Required]) Is Not Null))
```

## SQL

```sql
SELECT [Sales Brief Selection Marketing].[Sales Brief ID], [Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID], [Sales Brief Selection Marketing].[BBBEE Pillar], [Sales Brief Selection Marketing].[Minimum Companies Required], IIf([Principal Approve Candidate Leads]=1,\, IIf([Principal Approve Candidate]=1,\, IIf([Principal Subsidise Assessment Fee]=1,\, [Sales Brief Selection Marketing].[Subsidised Assessment Amount], IIf(Not IsNull([Cohort Ignition Qtr]),[Cohort Ignition Qtr] & \, IIf([Supporting Doc Affidavit (EME)]=True,\, [Sales Brief Selection Marketing].[Supply Chain Requirement] FROM [Sales Brief Selection Marketing] WHERE ((([Sales Brief Selection Marketing].[Minimum Companies Required]) Is Not Null))
```
