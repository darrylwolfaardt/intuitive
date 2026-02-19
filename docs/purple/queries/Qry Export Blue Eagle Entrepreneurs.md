# Query: Qry Export Blue Eagle Entrepreneurs

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Blue Eagle Recommendation Date]
- Entrepreneurs.[Blue Eagle Exported]
- Entrepreneurs.[First Name]
- Surname
- Entrepreneurs.[Email Address]
- Entrepreneurs.[Telephone Number]
- \

## Where Clause

```
(((Entrepreneurs.[Blue Eagle Recommendation Date]) Is Not Null) AND ((Entreprene
```

## SQL

```sql
SELECT Entrepreneurs.[Blue Eagle Recommendation Date], Entrepreneurs.[Blue Eagle Exported], Entrepreneurs.[First Name], Entrepreneurs.Surname, Entrepreneurs.[Email Address], Entrepreneurs.[Telephone Number], \ FROM [Entrepreneurs] WHERE (((Entrepreneurs.[Blue Eagle Recommendation Date]) Is Not Null) AND ((Entreprene
```
