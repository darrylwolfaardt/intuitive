# Table: People Disciplinary Hearing Process

**Primary Key:** People

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| People Disciplinary Hearing Process ID | Long | 4 | ✓ |  |
| People ID | Long | 4 |  |  |
| Date Captured | DateTime | 8 |  |  |
| Captured By | Text | 255 |  |  |
| Charges | Text | 255 |  |  |
| Hearing Date | DateTime | 8 |  |  |
| Chairperson | Text | 255 |  |  |
| Outcome | Text | 255 |  |  |
| Notes | Text | 255 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- People Disciplinary Hearing Process$People ID
- People Disciplinary Hearing Process$People Training Module ID
- People Disciplinary Hearing Process$PrimaryKey [PRIMARY KEY] [UNIQUE]
