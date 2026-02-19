# Query: DatabaseUsersVanadium

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- dbo_Lookups

## Columns Selected

- ValLnk1
- ShortNme
- ValTxt1
- Descr
- ValBln1
- Grp
- Id

## Where Clause

```
(((dbo_Lookups.Grp)=1))
```

## SQL

```sql
SELECT dbo_Lookups.ValLnk1, dbo_Lookups.ShortNme, dbo_Lookups.ValTxt1, dbo_Lookups.Descr, dbo_Lookups.ValBln1, dbo_Lookups.Grp, dbo_Lookups.Id FROM [dbo_Lookups] WHERE (((dbo_Lookups.Grp)=1))
```
