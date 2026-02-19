# Query: Qry Report Marketing Sub Campaign Spend

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Marketing
- Marketing Campaigns
- Principal Projects
- Marketing Sub Campaigns
- Principals

## Columns Selected

- IIf(IsNull([Project Name]),[Marketing Campaign],[Principal] & \
- [Marketing Sub Campaigns].[Marketing Sub Campaign Start Date]

## Where Clause

```
((([Marketing Sub Campaigns].[Marketing Sub Campaign Start Date])>=[Forms]![Frm 
```

## Order By

IIf(IsNull([Project Name]),[Marketing Campaign],[Principal] & \

## SQL

```sql
SELECT IIf(IsNull([Project Name]),[Marketing Campaign],[Principal] & \, [Marketing Sub Campaigns].[Marketing Sub Campaign Start Date] FROM [Marketing Sub Campaigns], [Marketing Campaigns], [Principal Projects], [Principals] WHERE ((([Marketing Sub Campaigns].[Marketing Sub Campaign Start Date])>=[Forms]![Frm 
```
