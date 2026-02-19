# Query: Jade Process Steps

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- dbo_Lookups

## Columns Selected

- Id
- ShortNme
- ValMem1
- Def
- Sorting
- Grp
- Id
- ValLnk1

## Where Clause

```
(((dbo_Lookups.Grp)=208))
```

## SQL

```sql
SELECT dbo_Lookups.Id, dbo_Lookups.ShortNme, dbo_Lookups.ValMem1, dbo_Lookups.Def, dbo_Lookups.Sorting, dbo_Lookups.Grp, dbo_Lookups.Id, dbo_Lookups.ValLnk1 FROM [dbo_Lookups] WHERE (((dbo_Lookups.Grp)=208))
```
