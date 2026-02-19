# Query: Principal Reports Sent Lookup

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- dbo_Lookups

## Columns Selected

- id
- ShortNme
- ValTxt1
- Sorting
- Grp
- Id
- ValLnk1

## Where Clause

```
(((dbo_Lookups.Grp)=16))
```

## SQL

```sql
SELECT dbo_Lookups.id, dbo_Lookups.ShortNme, dbo_Lookups.ValTxt1, dbo_Lookups.Sorting, dbo_Lookups.Grp, dbo_Lookups.Id, dbo_Lookups.ValLnk1 FROM [dbo_Lookups] WHERE (((dbo_Lookups.Grp)=16))
```
