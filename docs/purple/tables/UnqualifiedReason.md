# Table: UnqualifiedReason

**Primary Key:** Unqualified

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Unqualified Reason ID | Long | 4 | ✓ |  |
| Unqualified Reason | Text | 255 |  |  |
| Unqualified Text for External Use | Text | 255 |  |  |
| Last Modified By | Text | 255 |  |  |
| Date Modified | DateTime | 8 |  |  |
| Active | Boolean | 1 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- UnqualifiedReason$PrimaryKey [PRIMARY KEY] [UNIQUE]
