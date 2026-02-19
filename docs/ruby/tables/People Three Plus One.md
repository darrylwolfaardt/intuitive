# Table: People Three Plus One

**Primary Key:** People

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| People Three Plus One ID | Long | 4 | ✓ |  |
| People ID | Long | 4 |  |  |
| Date of Review | DateTime | 8 |  |  |
| Reviewed By | Text | 255 |  |  |
| Measurement Period From | DateTime | 8 |  |  |
| Measurement Period To | DateTime | 8 |  |  |
| Evidence to Adjust Score | Text | 255 |  |  |
| Adjust Percentage | Double | 8 |  |  |
| How Can Manager Serve Better | Text | 255 |  |  |
| High Leverage Development Target | Text | 255 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |
| Three Plus One Notes | Memo | - |  |  |

## Indexes

- People Three Plus One$People ID
- People Three Plus One$People Training Module ID
- People Three Plus One$PrimaryKey [PRIMARY KEY] [UNIQUE]
