# Table: Submissions Financial Data Edit History

**Primary Key:** Submission

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Submission Edit History ID | Long | 4 | ✓ |  |
| Entrepreneur Company ID | Long | 4 |  |  |
| Record Type | Text | 255 |  |  |
| Field Modified | Text | 255 |  |  |
| New Value | Double | 8 |  |  |
| Modified By | Text | 255 |  |  |
| Date Modified | DateTime | 8 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Submissions Financial Data Edit History$Entrepreneur Company ID
- Submissions Financial Data Edit History$PrimaryKey [PRIMARY KEY] [UNIQUE]
