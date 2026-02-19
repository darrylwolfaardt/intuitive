# Table: Application Assessments

**Primary Key:** Application

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Application Assessment ID | Long | 4 | ✓ |  |
| Application ID | Long | 4 |  |  |
| Assessment Type ID | Long | 4 |  |  |
| Assessment Score | Double | 8 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Application Assessments$Application Assessment ID
- Application Assessments$Application ID
- Application Assessments$Assessment Type ID
- Application Assessments$PrimaryKey [PRIMARY KEY] [UNIQUE]
