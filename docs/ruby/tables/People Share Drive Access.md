# Table: People Share Drive Access

**Primary Key:** People

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| People Share Drive Access ID | Long | 4 | ✓ |  |
| People ID | Long | 4 |  |  |
| Share Drive Access | Text | 255 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- People Share Drive Access$People ID
- People Share Drive Access$PrimaryKey [PRIMARY KEY] [UNIQUE]
