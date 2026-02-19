# Table: dbo_Product Purple Process

**Primary Key:** Product

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Product Purple Process ID | Long | 4 | ✓ |  |
| Product ID | Long | 4 |  |  |
| Purple Process Step ID | Long | 4 |  |  |
| Step Number | Long | 4 |  |  |
| Conditional on Step | Text | 255 |  |  |
| Purple Process Step Details | Memo | - |  |  |
| nPurple Process Step ID | Long | 4 |  |  |

## Indexes

- PK_Product Purple Process [PRIMARY KEY] [UNIQUE]
