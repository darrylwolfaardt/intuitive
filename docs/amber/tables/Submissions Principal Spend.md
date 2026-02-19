# Table: Submissions Principal Spend

**Primary Key:** Principal

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Principal Spend ID | Long | 4 | ✓ |  |
| Submission ID | Long | 4 |  |  |
| Entrepreneur Company Principal Project ID | Long | 4 |  |  |
| Principal Spend | Double | 8 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Submissions Principal Spend$Entrepreneur Company Principal Proje
- Submissions Principal Spend$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Submissions Principal Spend$Submission ID
