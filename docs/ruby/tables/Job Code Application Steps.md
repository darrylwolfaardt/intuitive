# Table: Job Code Application Steps

**Primary Key:** Job

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Job Code Application Step ID | Long | 4 | ✓ |  |
| Job ID | Long | 4 |  |  |
| Application Status ID | Long | 4 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Job Code Application Steps$Application Status ID
- Job Code Application Steps$Job Code Application Step ID
- Job Code Application Steps$Job ID
- Job Code Application Steps$PrimaryKey [PRIMARY KEY] [UNIQUE]
