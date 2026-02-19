# Table: ProvinceLookup

**Primary Key:** Province

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Province ID | Long | 4 | ✓ |  |
| Province | Text | 255 |  | ✓ |
| Active | Boolean | 1 |  |  |
| SouthAfrican | Boolean | 1 |  |  |
| Last Modified By | Text | 255 |  |  |
| Date Modified | DateTime | 8 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- ProvinceLookup$PrimaryKey [PRIMARY KEY] [UNIQUE]
