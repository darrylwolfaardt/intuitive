# Table: IndustryLookup

**Primary Key:** Industry

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Industry ID | Long | 4 | ✓ |  |
| Industry | Text | 255 |  | ✓ |
| Active | Boolean | 1 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |
| Blue Heart Pass at 45 | Boolean | 1 |  |  |

## Indexes

- IndustryLookup$PrimaryKey [PRIMARY KEY] [UNIQUE]
