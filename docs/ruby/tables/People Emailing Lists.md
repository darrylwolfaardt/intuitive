# Table: People Emailing Lists

**Primary Key:** People

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| People Emailing List ID | Long | 4 | ✓ |  |
| People ID | Long | 4 |  |  |
| Emailing List | Text | 255 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- People Emailing Lists$People ID
- People Emailing Lists$PrimaryKey [PRIMARY KEY] [UNIQUE]
