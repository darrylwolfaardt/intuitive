# Query: Qry SubRpt Termination Supplier List by Principal Project

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- vwPurpleSubRptTerminatedSupplierListbyPrincipalProject

## Columns Selected

- Count(vwPurpleSubRptTerminatedSupplierListbyPrincipalProject.[Entrepreneur ID])

## Where Clause

```
(((IIf(IsNull([Principal Project ID]),[Recommended Principal Project ID],[Princi
```

## SQL

```sql
SELECT Count(vwPurpleSubRptTerminatedSupplierListbyPrincipalProject.[Entrepreneur ID]) FROM [vwPurpleSubRptTerminatedSupplierListbyPrincipalProject] WHERE (((IIf(IsNull([Principal Project ID]),[Recommended Principal Project ID],[Princi
```
