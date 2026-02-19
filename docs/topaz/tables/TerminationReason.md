# Table: TerminationReason

**Primary Key:** Termination

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Termination Reason ID | Long | 4 | ✓ |  |
| Termination Reason | Text | 255 |  |  |
| Text for External Use | Text | 255 |  |  |
| Last Modified By | Text | 255 |  |  |
| Date Modified | DateTime | 8 |  |  |
| Active | Boolean | 1 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- TerminationReason$PrimaryKey [PRIMARY KEY] [UNIQUE]
