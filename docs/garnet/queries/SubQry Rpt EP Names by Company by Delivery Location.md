# Query: SubQry Rpt EP Names by Company by Delivery Location

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- vwGarnetCurrentOnProgEPsbyDeliveryLocwithPrincipalProjects

## Columns Selected

- vwGarnetCurrentOnProgEPsbyDeliveryLocwithPrincipalProjects.[Company Delivery Loc
- vwGarnetCurrentOnProgEPsbyDeliveryLocwithPrincipalProjects.[Entrepreneur Company
- Entrepreneur

## SQL

```sql
SELECT vwGarnetCurrentOnProgEPsbyDeliveryLocwithPrincipalProjects.[Company Delivery Loc, vwGarnetCurrentOnProgEPsbyDeliveryLocwithPrincipalProjects.[Entrepreneur Company, vwGarnetCurrentOnProgEPsbyDeliveryLocwithPrincipalProjects.Entrepreneur FROM [vwGarnetCurrentOnProgEPsbyDeliveryLocwithPrincipalProjects]
```
