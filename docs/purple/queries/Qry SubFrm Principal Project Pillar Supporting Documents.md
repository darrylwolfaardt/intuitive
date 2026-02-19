# Query: Qry SubFrm Principal Project Pillar Supporting Documents

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Principal

## Columns Selected

- [Principal Project Pillars].[Principal Project Pillar ID]
- IIf([Supporting Doc Affidavit (EME)]=True,\

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project Pillar ID], IIf([Supporting Doc Affidavit (EME)]=True,\ FROM [Principal Project Pillars]
```
