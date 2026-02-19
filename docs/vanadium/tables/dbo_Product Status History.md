# Table: dbo_Product Status History

**Primary Key:** Product

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Product Status History ID | Long | 4 | ✓ |  |
| Product ID | Long | 4 |  |  |
| Product Status ID | Long | 4 |  |  |
| Date Status Changed | DateTime | 8 |  |  |
| Status Modified By | Text | 255 |  |  |

## Indexes

- PK_Product Status History [PRIMARY KEY] [UNIQUE]
