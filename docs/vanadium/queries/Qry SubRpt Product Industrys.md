# Query: Qry SubRpt Product Industrys

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Product Industrys
- IndustryLookup
- Product

## Columns Selected

- [Product Industrys].[Product ID]
- Industry

## Order By

IndustryLookup.Industry

## SQL

```sql
SELECT [Product Industrys].[Product ID], IndustryLookup.Industry FROM [Product Industrys], [IndustryLookup]
```
