# Table: Distribution Models Proposal

**Primary Key:** Distribution

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Distribution Model ID | Long | 4 | ✓ |  |
| Distribution Model | Text | 255 |  |  |
| Distribution Model Code | Text | 255 |  |  |
| Active | Boolean | 1 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Distribution Models Proposal$PrimaryKey [PRIMARY KEY] [UNIQUE]
