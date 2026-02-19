# Query: Qry Get Amount Remaining by Principal Project Pillar

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal
- Principal Project Pillars
- SubQry Sum Total Replaced Billed to Date by Prin Project Pillar
- SubQry Sum Total Replaced Selection Fee by Prin Project Pillar
- Qry Sum Total Sponsorship by Principal Project Pillar

## Columns Selected

- [Principal Project Pillars].[Principal Project Pillar ID]
- [Principal Project Pillars].[Amount Sponsored]
- [Amount Sponsored]-(IIf(IsNull([Total Sponsorship Amt]),0,[Total Sponsorship Amt

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project Pillar ID], [Principal Project Pillars].[Amount Sponsored], [Amount Sponsored]-(IIf(IsNull([Total Sponsorship Amt]),0,[Total Sponsorship Amt FROM [Principal Project Pillars], [Qry Sum Total Sponsorship by Principal Project Pillar], [SubQry Sum Total Replaced Billed to Date by Prin Project Pillar], [SubQry Sum Total Replaced Selection Fee by Prin Project Pillar]
```
