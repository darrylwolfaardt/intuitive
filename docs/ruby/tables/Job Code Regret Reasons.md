# Table: Job Code Regret Reasons

**Primary Key:** Job

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Job Code Regret Reason ID | Long | 4 | ✓ |  |
| Job ID | Long | 4 |  |  |
| Regret Reason ID | Long | 4 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Job Code Regret Reasons$Job Code Regret Reason ID
- Job Code Regret Reasons$Job ID
- Job Code Regret Reasons$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Job Code Regret Reasons$Regret Reason ID
