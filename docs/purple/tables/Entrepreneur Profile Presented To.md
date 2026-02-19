# Table: Entrepreneur Profile Presented To

**Primary Key:** Entrepreneur

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Entrepreneur Profile Presented To ID | Long | 4 | ✓ |  |
| Entrepreneur ID | Long | 4 |  |  |
| Principal Project ID | Long | 4 |  |  |
| Solutions Architect | Text | 255 |  |  |
| Date Presented | DateTime | 8 |  |  |
| Result Date | DateTime | 8 |  |  |
| Result | Text | 255 |  |  |

## Indexes

- Entrepreneur Profile Presented To$Entrepreneur ID
- Entrepreneur Profile Presented To$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Entrepreneur Profile Presented To$Principal Project ID
