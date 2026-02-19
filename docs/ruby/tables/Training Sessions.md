# Table: Training Sessions

**Primary Key:** Training

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Training Session ID | Long | 4 | ✓ |  |
| Session | Text | 255 |  |  |
| Session Descriptor | Text | 255 |  |  |
| Session Purpose | Text | 255 |  |  |
| Number of Sessions | Long | 4 |  |  |
| Quiz | Long | 4 |  |  |
| Quiz Version | Text | 255 |  |  |
| Session Cost | Double | 8 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Training Sessions$Number of Sessions
- Training Sessions$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Training Sessions$Training Module ID
