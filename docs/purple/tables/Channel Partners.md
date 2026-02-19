# Table: Channel Partners

**Primary Key:** Channel

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Channel Partner ID | Long | 4 | ✓ |  |
| Channel Partner | Text | 255 |  |  |
| Active | Boolean | 1 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Channel Partners$PrimaryKey [PRIMARY KEY] [UNIQUE]
