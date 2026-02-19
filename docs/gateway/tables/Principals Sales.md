# Table: Principals Sales

**Primary Key:** Principal

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Principal ID | Long | 4 | ✓ |  |
| Principal | Text | 255 |  | ✓ |
| Physical Address 1 | Text | 255 |  |  |
| Physical Address 2 | Text | 255 |  |  |
| Physical Address 3 | Text | 255 |  |  |
| Physical Address 4 | Text | 255 |  |  |
| Company Website | Text | 255 |  |  |
| Industry ID | Long | 4 |  |  |
| Industry Charter | Text | 255 |  |  |
| Financial Year End | Text | 255 |  |  |
| Client Tier ID | Long | 4 |  |  |
| Sales Force Principal ID | Text | 50 |  |  |

## Indexes

- Principals Sales$Industry ID
- Principals Sales$PrimaryKey [PRIMARY KEY] [UNIQUE]
