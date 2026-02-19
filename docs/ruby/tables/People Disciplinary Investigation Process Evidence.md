# Table: People Disciplinary Investigation Process Evidence

**Primary Key:** People

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| People Disciplinary Investigation Process Evidence ID | Long | 4 | ✓ |  |
| People Disciplinary Investigation Process ID | Long | 4 |  |  |
| Evidence | Text | 255 |  |  |
| Evidence Location | Text | 255 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- People Disciplinary Investigation Process Evidence$People ID
- People Disciplinary Investigation Process Evidence$People Traini
- People Disciplinary Investigation Process Evidence$PrimaryKey [PRIMARY KEY] [UNIQUE]
