# Query: Qry Report Marketing Spend Current Principal Projects

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- MarketingCampaignStatus
- Marketing Campaigns
- Principal Projects
- Qry Budget Spend Totals by Marketing Campaign
- Principals

## Columns Selected

- [Principal Projects].[Principal Project ID]
- [Principal] & \
- [Principal Projects].[Contract Start Date]

## Where Clause

```
((([Principal Projects].[Contract End Date])>=Date()))
```

## SQL

```sql
SELECT [Principal Projects].[Principal Project ID], [Principal] & \, [Principal Projects].[Contract Start Date] FROM [Principals], [Principal Projects], [Marketing Campaigns], [Qry Budget Spend Totals by Marketing Campaign], [MarketingCampaignStatus] WHERE ((([Principal Projects].[Contract End Date])>=Date()))
```
