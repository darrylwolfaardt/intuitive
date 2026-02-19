# Table: Archive Entrepreneur Purple Panelists

**Primary Key:** Archive

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Archive Entrepreneur Purple Panelist ID | Long | 4 | ✓ |  |
| Entrepreneur ID | Long | 4 |  |  |
| Purple Panelist | Text | 255 |  |  |
| Purple Panelist Score | Double | 8 |  |  |
| Convener | Boolean | 1 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Archive Entrepreneur Purple Panelists$Entrepreneur ID
- Archive Entrepreneur Purple Panelists$PrimaryKey [PRIMARY KEY] [UNIQUE]
