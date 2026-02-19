# Table: Job Code Training Sessions

**Primary Key:** Job

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Job Code Training Session ID | Long | 4 | ✓ |  |
| Job ID | Long | 4 |  |  |
| Training Type ID | Long | 4 |  |  |
| Training Course ID | Long | 4 |  |  |
| Training Session ID | Long | 4 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Job Code Training Sessions$Application Status ID
- Job Code Training Sessions$Course ID
- Job Code Training Sessions$Job Code Application Step ID
- Job Code Training Sessions$Job ID
- Job Code Training Sessions$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Job Code Training Sessions$Training Type ID
