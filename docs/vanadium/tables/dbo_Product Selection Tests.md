# Table: dbo_Product Selection Tests

**Primary Key:** Product

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Product Selection Test ID | Long | 4 | ✓ |  |
| Product ID | Long | 4 |  |  |
| Phase Number | Long | 4 |  |  |
| Selection Test | Text | 255 |  |  |
| Gate | Long | 4 |  |  |
| Percentage to Pass | Text | 255 |  |  |
| Average | Integer | 2 |  |  |

## Indexes

- PK_Product Selection Tests [PRIMARY KEY] [UNIQUE]
