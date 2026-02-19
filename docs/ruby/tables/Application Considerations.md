# Table: Application Considerations

**Primary Key:** Application

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Application Consideration ID | Long | 4 | ✓ |  |
| Application ID | Long | 4 |  |  |
| Job ID | Long | 4 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Application Considerations$Job ID
- Application Considerations$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Application Considerations$Submission ID
- Application Considerations$Submission ID1
