# Table: People Probation Interview Action Items

**Primary Key:** People

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| People Probation Action Item ID | Long | 4 | ✓ |  |
| People ID | Long | 4 |  |  |
| Date Recorded | DateTime | 8 |  |  |
| Action | Text | 255 |  |  |
| Reason | Text | 255 |  |  |
| Responsible Person | Text | 255 |  |  |
| By When | Text | 255 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- People Probation Interview Action Items$People Probation Action
- People Probation Interview Action Items$People Probation Intervi
- People Probation Interview Action Items$PrimaryKey [PRIMARY KEY] [UNIQUE]
