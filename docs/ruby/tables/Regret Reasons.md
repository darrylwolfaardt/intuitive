# Table: Regret Reasons

**Primary Key:** Regret

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Regret Reason ID | Long | 4 | ✓ |  |
| Regret Reason | Text | 255 |  |  |
| Always Include | Boolean | 1 |  |  |
| Sort Order | Long | 4 |  |  |
| Active | Boolean | 1 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Regret Reasons$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Regret Reasons$Submission Status ID
