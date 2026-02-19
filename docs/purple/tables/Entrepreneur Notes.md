# Table: Entrepreneur Notes

**Primary Key:** Entrepreneur

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Entrepreneur Note ID | Long | 4 | ✓ |  |
| Entrepreneur ID | Long | 4 |  |  |
| Note Date | DateTime | 8 |  |  |
| Notes | Text | 255 |  |  |

## Indexes

- Entrepreneur Notes$Entrepreneur ID
- Entrepreneur Notes$PrimaryKey [PRIMARY KEY] [UNIQUE]
