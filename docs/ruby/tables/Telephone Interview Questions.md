# Table: Telephone Interview Questions

**Primary Key:** Telephone

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Telephone Interview Question ID | Long | 4 | ✓ |  |
| TI Question Category ID | Long | 4 |  |  |
| Telephone Interview Question | Memo | - |  |  |
| Telephone Interview Question Detail | Memo | - |  |  |
| Default Question | Boolean | 1 |  |  |
| Do Not Print This Question | Boolean | 1 |  |  |
| Sort Order | Long | 4 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Telephone Interview Questions$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Telephone Interview Questions$Telephone Interview Question ID
- Telephone Interview Questions$TI Question Category ID
