# Query: Qry SubRpt Executive Daily Summary New Applications

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Applications

## Columns Selected

- Count(Applications.[Application ID])

## Where Clause

```
(((Applications.[Application Date])=[Forms]![Frm Reports Single Date Dialog]![St
```

## SQL

```sql
SELECT Count(Applications.[Application ID]) FROM [Applications] WHERE (((Applications.[Application Date])=[Forms]![Frm Reports Single Date Dialog]![St
```
