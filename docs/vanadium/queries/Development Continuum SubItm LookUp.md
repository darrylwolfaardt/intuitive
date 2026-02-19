# Query: Development Continuum SubItm LookUp

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- dbo_Lookups

## Columns Selected

- Id
- ShortNme
- Grp
- ValLnk1

## Where Clause

```
(((dbo_Lookups.Grp)=21))
```

## SQL

```sql
SELECT dbo_Lookups.Id, dbo_Lookups.ShortNme, dbo_Lookups.Grp, dbo_Lookups.ValLnk1 FROM [dbo_Lookups] WHERE (((dbo_Lookups.Grp)=21))
```
