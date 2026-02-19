# Table: Entrepreneur Business Partners

**Primary Key:** Entrepreneur

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Entrepreneur Partner ID | Long | 4 | ✓ |  |
| Entrepreneur ID | Long | 4 |  |  |
| Child Entrepreneur ID | Long | 4 |  |  |

## Indexes

- Entrepreneur Business Partners$Child Entrepreneur ID
- Entrepreneur Business Partners$Entrepreneur ID
- Entrepreneur Business Partners$PrimaryKey [PRIMARY KEY] [UNIQUE]
