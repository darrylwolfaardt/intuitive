# Table: People Three Plus One Feedback

**Primary Key:** People

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| People Feedback ID | Long | 4 | ✓ |  |
| People Three Plus One ID | Long | 4 |  |  |
| Feedback Element | Text | 255 |  |  |
| Positive Feedback | Text | 255 |  |  |
| Needs Work | Text | 255 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- People Three Plus One Feedback$People ISP Contract ID
- People Three Plus One Feedback$People Three Plus One ID
- People Three Plus One Feedback$PrimaryKey [PRIMARY KEY] [UNIQUE]
