# Query: Qry Sum Submission Financials by Company

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Submissions

## Columns Selected

- Submissions.[Entrepreneur Company ID]
- Submissions.[Submission Status ID]
- Sum(Submissions.Turnover)
- Sum(IIf(IsNull([Turnover]),0,[Turnover])-IIf(IsNull([Cost of Sales]),0,[Cost of 
- Sum((IIf(IsNull([Turnover]),0,[Turnover])-IIf(IsNull([Cost of Sales]),0,[Cost of
- Sum(Submissions.Salaries)
- Sum(Submissions.[Net Asset Value])

## SQL

```sql
SELECT Submissions.[Entrepreneur Company ID], Submissions.[Submission Status ID], Sum(Submissions.Turnover), Sum(IIf(IsNull([Turnover]),0,[Turnover])-IIf(IsNull([Cost of Sales]),0,[Cost of , Sum((IIf(IsNull([Turnover]),0,[Turnover])-IIf(IsNull([Cost of Sales]),0,[Cost of, Sum(Submissions.Salaries), Sum(Submissions.[Net Asset Value]) FROM [Submissions]
```
