# Query: Qry Sum Pre-Ignition Financials by Company

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Pre Ignition Financials
- Entrepreneur

## Columns Selected

- [Entrepreneur Company Pre Ignition Financials].[Entrepreneur Company ID]
- Sum([Entrepreneur Company Pre Ignition Financials].Turnover)
- Sum(IIf(IsNull([Turnover]),0,[Turnover])-IIf(IsNull([Cost of Sales]),0,[Cost of 
- Sum((IIf(IsNull([Turnover]),0,[Turnover])-IIf(IsNull([Cost of Sales]),0,[Cost of
- Sum([Entrepreneur Company Pre Ignition Financials].Salaries)
- Sum([Entrepreneur Company Pre Ignition Financials].[Net Asset Value])

## SQL

```sql
SELECT [Entrepreneur Company Pre Ignition Financials].[Entrepreneur Company ID], Sum([Entrepreneur Company Pre Ignition Financials].Turnover), Sum(IIf(IsNull([Turnover]),0,[Turnover])-IIf(IsNull([Cost of Sales]),0,[Cost of , Sum((IIf(IsNull([Turnover]),0,[Turnover])-IIf(IsNull([Cost of Sales]),0,[Cost of, Sum([Entrepreneur Company Pre Ignition Financials].Salaries), Sum([Entrepreneur Company Pre Ignition Financials].[Net Asset Value]) FROM [Entrepreneur Company Pre Ignition Financials]
```
