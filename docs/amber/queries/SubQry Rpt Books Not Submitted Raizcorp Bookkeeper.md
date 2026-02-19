# Query: SubQry Rpt Books Not Submitted Raizcorp Bookkeeper

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Submissions

## Columns Selected

- Submissions.[Entrepreneur Company ID]
- Submissions.[Submission Month]
- Submissions.[Submission Year]

## Where Clause

```
(((Submissions.[Submission Month])=Forms![Frm Reports Books Not Submitted Dialog
```

## SQL

```sql
SELECT Submissions.[Entrepreneur Company ID], Submissions.[Submission Month], Submissions.[Submission Year] FROM [Submissions] WHERE (((Submissions.[Submission Month])=Forms![Frm Reports Books Not Submitted Dialog
```
