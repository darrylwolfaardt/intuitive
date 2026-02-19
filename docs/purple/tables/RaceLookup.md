# Table: RaceLookup

**Primary Key:** Race

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Race ID | Long | 4 | ✓ |  |
| Race | Text | 255 |  | ✓ |
| Active | Boolean | 1 |  |  |
| Last Modified By | Text | 255 |  |  |
| Date Modified | DateTime | 8 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- RaceLookup$PrimaryKey [PRIMARY KEY] [UNIQUE]
