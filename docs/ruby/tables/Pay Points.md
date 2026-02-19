# Table: Pay Points

**Primary Key:** Pay

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Pay Point ID | Long | 4 | ✓ |  |
| Pay Point | Text | 255 |  |  |
| Active | Boolean | 1 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Pay Points$Pay Point ID
- Pay Points$PrimaryKey [PRIMARY KEY] [UNIQUE]
