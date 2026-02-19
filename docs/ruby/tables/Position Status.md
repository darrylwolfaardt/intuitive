# Table: Position Status

**Primary Key:** Position

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Position Status ID | Long | 4 | ✓ |  |
| Position Status | Text | 255 |  |  |
| Sort Order | Long | 4 |  |  |
| Active | Boolean | 1 |  |  |
| Which Dashboard | Long | 4 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Position Status$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Position Status$Submission Status ID
