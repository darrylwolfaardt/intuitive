# Table: People Disciplinary Investigation Process

**Primary Key:** People

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| People Disciplinary Investigation Process ID | Long | 4 | ✓ |  |
| People ID | Long | 4 |  |  |
| Date Started | DateTime | 8 |  |  |
| Started By | Text | 255 |  |  |
| Reason | Text | 255 |  |  |
| Notes | Text | 255 |  |  |
| Date Closed | DateTime | 8 |  |  |
| Result | Text | 255 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- People Disciplinary Investigation Process$People ID
- People Disciplinary Investigation Process$People Training Module
- People Disciplinary Investigation Process$PrimaryKey [PRIMARY KEY] [UNIQUE]
