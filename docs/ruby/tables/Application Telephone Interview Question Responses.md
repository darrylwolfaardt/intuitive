# Table: Application Telephone Interview Question Responses

**Primary Key:** Application

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Application TI Question Response ID | Long | 4 | ✓ |  |
| Application ID | Long | 4 |  |  |
| Telephone Interview Question ID | Long | 4 |  |  |
| Telephone Interview Response | Memo | - |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Application Telephone Interview Question Responses$Application I
- Application Telephone Interview Question Responses$Application T
- Application Telephone Interview Question Responses$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Application Telephone Interview Question Responses$Telephone Int
