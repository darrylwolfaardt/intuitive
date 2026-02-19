# Table: Products Proposal

**Primary Key:** Product

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Product ID | Long | 4 | ✓ |  |
| Product | Text | 255 |  | ✓ |
| Active | Boolean | 1 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Products Proposal$PrimaryKey [PRIMARY KEY] [UNIQUE]
