# Table: Entrepreneur Company Status History

**Primary Key:** Entrepreneur

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Entrepreneur Company Status ID | Long | 4 | ✓ |  |
| Entrepreneur Company ID | Long | 4 |  |  |
| Company Status ID | Long | 4 |  |  |
| Date Status Changed | DateTime | 8 |  |  |
| Status Modified By | Text | 255 |  |  |

## Indexes

- Entrepreneur Company Status History$Company Status ID
- Entrepreneur Company Status History$Entrepreneur Company ID
- Entrepreneur Company Status History$PrimaryKey [PRIMARY KEY] [UNIQUE]
