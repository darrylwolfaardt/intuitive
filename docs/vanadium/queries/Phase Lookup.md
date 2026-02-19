# Query: Phase Lookup

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- dbo_Lookups

## Columns Selected

- ValLnk1
- ShortNme
- ValLnk2
- Grp
- Id

## Where Clause

```
(((dbo_Lookups.Grp)=15))
```

## SQL

```sql
SELECT dbo_Lookups.ValLnk1, dbo_Lookups.ShortNme, dbo_Lookups.ValLnk2, dbo_Lookups.Grp, dbo_Lookups.Id FROM [dbo_Lookups] WHERE (((dbo_Lookups.Grp)=15))
```
