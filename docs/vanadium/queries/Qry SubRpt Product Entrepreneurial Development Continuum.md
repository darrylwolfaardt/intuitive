# Query: Qry SubRpt Product Entrepreneurial Development Continuum

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Development Continuum LookUp
- Entrepreneur
- Product Entrepreneurial Development Continuum

## Columns Selected

- [Product Entrepreneurial Development Continuum].[Product ID]
- [Entrepreneur Development Continuum LookUp].[EP Development Continuum]
- Categories

## SQL

```sql
SELECT [Product Entrepreneurial Development Continuum].[Product ID], [Entrepreneur Development Continuum LookUp].[EP Development Continuum], [Entrepreneur Development Continuum LookUp].Categories FROM [Entrepreneur Development Continuum LookUp], [Product Entrepreneurial Development Continuum]
```
