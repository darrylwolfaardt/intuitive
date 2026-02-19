# Table: Entrepreneur Status History

**Primary Key:** Entrepreneur

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Entrepreneur Status ID | Long | 4 | ✓ |  |
| Entrepreneur ID | Long | 4 |  |  |
| Process Status ID | Long | 4 |  |  |
| Process Status Notes | Text | 255 |  |  |
| Date Status Changed | DateTime | 8 |  |  |
| Status Modified By | Text | 255 |  |  |

## Indexes

- Entrepreneur Status History$Entrepreneur ID
- Entrepreneur Status History$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Entrepreneur Status History$Process Status ID
