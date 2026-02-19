# Table: People Disciplinary Grievance Process

**Primary Key:** People

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| People Disciplinary Grievance Process ID | Long | 4 | ✓ |  |
| People ID | Long | 4 |  |  |
| Date Captured | DateTime | 8 |  |  |
| Captured By | Text | 255 |  |  |
| Reason Provided | Text | 255 |  |  |
| Lodged Against | Text | 255 |  |  |
| Record of Steps Taken | Memo | - |  |  |
| Record of Consultation Dates | Memo | - |  |  |
| Outcome | Text | 255 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- People Disciplinary Grievance Process$People ID
- People Disciplinary Grievance Process$People Training Module ID
- People Disciplinary Grievance Process$PrimaryKey [PRIMARY KEY] [UNIQUE]
