# Table: MarketingBudgetStatus

**Primary Key:** Marketing

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Marketing Budget Status ID | Long | 4 | ✓ |  |
| Status | Text | 255 |  |  |
| Active | Boolean | 1 |  |  |
| Sort Order | Double | 8 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- MarketingBudgetStatus$PrimaryKey [PRIMARY KEY] [UNIQUE]
