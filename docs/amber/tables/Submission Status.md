# Table: Submission Status

**Primary Key:** Submission

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Submission Status ID | Long | 4 | ✓ |  |
| Submission Status | Text | 255 |  |  |
| Own Bookkeeper Only | Boolean | 1 |  |  |
| Sort Order | Long | 4 |  |  |
| Active | Boolean | 1 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Submission Status$PrimaryKey [PRIMARY KEY] [UNIQUE]
