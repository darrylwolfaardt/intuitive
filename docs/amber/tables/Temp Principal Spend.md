# Table: Temp Principal Spend

**Primary Key:** Temp

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Temp ID | Long | 4 |  |  |
| Principal Spend ID | Long | 4 |  |  |
| Submission ID | Long | 4 |  |  |
| Entrepreneur Company Principal Project ID | Long | 4 |  |  |
| Principal Spend | Double | 8 |  |  |
| Delete it | Boolean | 1 |  |  |

## Indexes

- Entrepreneur Company Principal Project ID
- PrimaryKey [PRIMARY KEY] [UNIQUE]
- Principal Spend ID
- Submission ID
- Temp ID
