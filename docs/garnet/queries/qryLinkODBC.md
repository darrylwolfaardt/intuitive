# Query: qryLinkODBC

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- zstblODBC_db
- zstblODBC_tables

## Columns Selected

- Driver
- ServerName
- DBName
- Authentication
- UID
- PWD
- Hidden
- TableName
- SourceTableName
- AfterDDL

## Where Clause

```
(((zstblODBC_db.SelectDB)=True) AND ((zstblODBC_tables.Link)=True))
```

## SQL

```sql
SELECT zstblODBC_db.Driver, zstblODBC_db.ServerName, zstblODBC_db.DBName, zstblODBC_db.Authentication, zstblODBC_db.UID, zstblODBC_db.PWD, zstblODBC_tables.Hidden, zstblODBC_tables.TableName, zstblODBC_tables.SourceTableName, zstblODBC_tables.AfterDDL FROM [zstblODBC_db], [zstblODBC_tables] WHERE (((zstblODBC_db.SelectDB)=True) AND ((zstblODBC_tables.Link)=True))
```
