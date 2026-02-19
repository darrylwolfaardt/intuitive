# Table: Metrics

**Primary Key:** Metric

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Metric ID | Long | 4 | ✓ |  |
| Metric | Memo | - |  | ✓ |
| Metric Description | Memo | - |  |  |
| Default Metric | Boolean | 1 |  |  |
| Sort Order | Long | 4 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Metrics$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Metrics$Telephone Interview Question ID
