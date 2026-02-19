# Query: Qry SubRpt Companies in Principal SD Letter

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Programme Years
- Principal Project Pillars
- CompanyProgrammeYearStatus
- Entrepreneur Company
- Entrepreneur
- Entrepreneur Company Principal Projects

## Columns Selected

- [Principal Project Pillars].[Principal Project ID]
- [Entrepreneur Company].[Entrepreneur Company ID]
- [Entrepreneur Company].[Company Name]
- [Entrepreneur Company].[Trading As]
- [Entrepreneur Company].[Brief Description of Business]
- [Principal Project Pillars].[BBBEE Pillar]
- CompanyProgrammeYearStatus.[Programme Year Status]
- [Entrepreneur Company Principal Projects].[Replacement Status]

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project ID], [Entrepreneur Company].[Entrepreneur Company ID], [Entrepreneur Company].[Company Name], [Entrepreneur Company].[Trading As], [Entrepreneur Company].[Brief Description of Business], [Principal Project Pillars].[BBBEE Pillar], CompanyProgrammeYearStatus.[Programme Year Status], [Entrepreneur Company Principal Projects].[Replacement Status] FROM [Entrepreneur Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects], [Principal Project Pillars], [CompanyProgrammeYearStatus]
```
