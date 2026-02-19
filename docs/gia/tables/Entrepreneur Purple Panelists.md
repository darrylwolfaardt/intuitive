# Table: Entrepreneur Purple Panelists

**Primary Key:** Entrepreneur

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Entrepreneur Purple Panelist ID | Long | 4 | ✓ |  |
| Entrepreneur ID | Long | 4 |  |  |
| Purple Panelist | Text | 255 |  |  |
| Purple Panelist Score | Double | 8 |  |  |
| Convener | Boolean | 1 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Entrepreneur Purple Panelists$Entrepreneur ID
- Entrepreneur Purple Panelists$PrimaryKey [PRIMARY KEY] [UNIQUE]
