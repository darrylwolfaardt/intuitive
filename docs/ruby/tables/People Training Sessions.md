# Table: People Training Sessions

**Primary Key:** People

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| People Training Session ID | Long | 4 | ✓ |  |
| People ID | Long | 4 |  |  |
| Job Code Training Session ID | Long | 4 |  |  |
| Date Scheduled | DateTime | 8 |  |  |
| Date Completed | DateTime | 8 |  |  |
| Quiz Score | Long | 4 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |
| People Training Module Status ID | Long | 4 |  |  |

## Indexes

- People Training Sessions$Job Code Training Module ID
- People Training Sessions$People ID
- People Training Sessions$People Training Module ID
- People Training Sessions$PrimaryKey [PRIMARY KEY] [UNIQUE]
