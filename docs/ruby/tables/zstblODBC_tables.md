# Table: zstblODBC_tables

**Primary Key:** TableID

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| TableID | Long | 4 |  | ✓ |
| Link | Boolean | 1 |  |  |
| Hidden | Boolean | 1 |  |  |
| DatabaseName | Text | 255 |  |  |
| TableName | Text | 255 |  |  |
| SourceTableName | Text | 255 |  |  |
| AfterDDL | Text | 255 |  |  |
| Comment | Text | 255 |  |  |
| DateAdded | DateTime | 8 | ✓ |  |

## Indexes

- ndxTableName [UNIQUE]
- PrimaryKey [PRIMARY KEY] [UNIQUE]
