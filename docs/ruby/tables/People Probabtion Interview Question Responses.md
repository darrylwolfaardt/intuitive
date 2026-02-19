# Table: People Probabtion Interview Question Responses

**Primary Key:** People

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| People Probation Interview Question Response ID | Long | 4 | ✓ |  |
| People Probation Interview ID | Long | 4 |  |  |
| Probation Interview Question | Memo | - |  |  |
| Probation Interview Detail | Memo | - |  |  |
| Probation Interview Answer | Text | 255 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- People Probabtion Interview Question Responses$People ID
- People Probabtion Interview Question Responses$People Training M
- People Probabtion Interview Question Responses$PrimaryKey [PRIMARY KEY] [UNIQUE]
