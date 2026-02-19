# Table: SourceCategoryLookup

**Primary Key:** Source

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Source Category ID | Long | 4 | ✓ |  |
| Source Category | Text | 255 |  |  |
| Active | Boolean | 1 |  |  |
| Last Modified By | Text | 255 |  |  |
| Date Modified | Text | 255 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- SourceCategoryLookup$PrimaryKey [PRIMARY KEY] [UNIQUE]
