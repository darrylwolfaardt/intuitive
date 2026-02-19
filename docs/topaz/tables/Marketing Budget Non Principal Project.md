# Table: Marketing Budget Non Principal Project

**Primary Key:** Marketing

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Marketing Budget ID | Long | 4 | ✓ |  |
| Date Budget Created | DateTime | 8 |  |  |
| Marketing Budget Status ID | Long | 4 |  |  |
| Budget Year | Long | 4 |  |  |
| Budget Description | Text | 255 |  |  |
| Budget Amount | Double | 8 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Marketing Budget Non Principal Project$Marketing Budget Status I
- Marketing Budget Non Principal Project$PrimaryKey [PRIMARY KEY] [UNIQUE]
