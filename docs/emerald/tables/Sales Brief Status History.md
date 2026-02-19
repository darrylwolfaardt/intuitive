# Table: Sales Brief Status History

**Primary Key:** Sales

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Sales Brief Status History ID | Long | 4 | ✓ |  |
| Sales Brief ID | Long | 4 |  |  |
| Sales Brief Status ID | Long | 4 |  |  |
| Date Status Changed | DateTime | 8 |  |  |
| Status Modified By | Text | 255 |  |  |

## Indexes

- Sales Brief Status History$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Sales Brief Status History$Sales Brief ID
- Sales Brief Status History$Sales Brief Status ID
