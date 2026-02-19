# Query: Entrepreneur Development Continuum LookUp

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- dbo_Lookups

## Columns Selected

- Id
- ShortNme
- ValTxt1
- Grp
- Id
- ValLnk1

## Where Clause

```
(((dbo_Lookups.Grp)=20))
```

## SQL

```sql
SELECT dbo_Lookups.Id, dbo_Lookups.ShortNme, dbo_Lookups.ValTxt1, dbo_Lookups.Grp, dbo_Lookups.Id, dbo_Lookups.ValLnk1 FROM [dbo_Lookups] WHERE (((dbo_Lookups.Grp)=20))
```
