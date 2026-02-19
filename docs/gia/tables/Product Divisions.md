# Table: Product Divisions

**Primary Key:** Product

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Product Division ID | Long | 4 | ✓ |  |
| Product ID | Long | 4 |  |  |
| Division ID | Long | 4 |  |  |
| BEE Certificate Required | Boolean | 1 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Product Divisions$Division ID
- Product Divisions$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Product Divisions$Product ID
