# Query: SubQry Rpt Selection Team Activity Summary Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company
- CompanyProgrammeYearStatus
- ProcessStatus
- Entrepreneur Company Programme Years
- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Date Record Created]
- Entrepreneurs.[Delivery Location ID]
- Entrepreneurs.[Entrepreneur ID]
- Entrepreneurs.[Process Status ID]
- Status
- ProcessStatus.[Step Number]
- Entrepreneurs.[Entrepreneurial Assessment Results]
- Entrepreneurs.[PP Results]
- [Entrepreneur Company Programme Years].[Company Programme Year Status ID]
- CompanyProgrammeYearStatus.[Programme Year Status]

## Where Clause

```
(((Entrepreneurs.[Date Record Created])>=[Forms]![Frm Reports Date Dialog]![Star
```

## SQL

```sql
SELECT Entrepreneurs.[Date Record Created], Entrepreneurs.[Delivery Location ID], Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[Process Status ID], ProcessStatus.Status, ProcessStatus.[Step Number], Entrepreneurs.[Entrepreneurial Assessment Results], Entrepreneurs.[PP Results], [Entrepreneur Company Programme Years].[Company Programme Year Status ID], CompanyProgrammeYearStatus.[Programme Year Status] FROM [Entrepreneurs], [ProcessStatus], [Entrepreneur Company], [Entrepreneur Company Programme Years], [CompanyProgrammeYearStatus] WHERE (((Entrepreneurs.[Date Record Created])>=[Forms]![Frm Reports Date Dialog]![Star
```
