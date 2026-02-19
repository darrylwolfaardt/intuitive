# Table: TurnoverCategoriesLookup

**Primary Key:** Turnover

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Turnover Category ID | Long | 4 | ✓ |  |
| Turnover Category | Text | 255 |  |  |
| Active | Boolean | 1 |  |  |
| Last Modified By | Text | 255 |  |  |
| Date Modified | DateTime | 8 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- TurnoverCategoriesLookup$PrimaryKey [PRIMARY KEY] [UNIQUE]
