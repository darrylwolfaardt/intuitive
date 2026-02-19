# Table: People Poor Performance Checkin

**Primary Key:** People

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| People Poor Performance Checkin ID | Long | 4 | ✓ |  |
| People ID | Long | 4 |  |  |
| Checkin Date | DateTime | 8 |  |  |
| Progress Since Last Session | Text | 255 |  |  |
| Raizcorpuscle Performance | Text | 255 |  |  |
| Problematic Elements | Text | 255 |  |  |
| What Has Gone Well | Text | 255 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- People Poor Performance Checkin$People ID
- People Poor Performance Checkin$People Training Module ID
- People Poor Performance Checkin$PrimaryKey [PRIMARY KEY] [UNIQUE]
