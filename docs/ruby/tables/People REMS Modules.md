# Table: People REMS Modules

**Primary Key:** People

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| People REMS Modules ID | Long | 4 | ✓ |  |
| People ID | Long | 4 |  |  |
| REMS Module | Text | 255 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- People REMS Modules$People ID
- People REMS Modules$PrimaryKey [PRIMARY KEY] [UNIQUE]
