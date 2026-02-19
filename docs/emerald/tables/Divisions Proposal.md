# Table: Divisions Proposal

**Primary Key:** Division

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Division ID | Long | 4 | ✓ |  |
| Division | Text | 255 |  | ✓ |
| Active | Boolean | 1 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Divisions Proposal$PrimaryKey [PRIMARY KEY] [UNIQUE]
