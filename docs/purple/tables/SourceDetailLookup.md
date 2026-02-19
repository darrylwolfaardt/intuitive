# Table: SourceDetailLookup

**Primary Key:** Source

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Source Detail ID | Long | 4 | ✓ |  |
| Source Detail | Text | 255 |  |  |
| Last Modified By | Text | 255 |  |  |
| Date Modified | DateTime | 8 |  |  |
| Active | Boolean | 1 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- SourceDetailLookup$PrimaryKey [PRIMARY KEY] [UNIQUE]
