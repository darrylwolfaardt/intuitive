# Table: dbo_Purple Process Steps

**Primary Key:** Purple

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Purple Process Step ID | Long | 4 | ✓ |  |
| Purple Process Step | Text | 255 |  |  |
| Purple Process Step Details | Memo | - |  |  |
| Conditional on Step | Text | 255 |  |  |
| Default Step | Integer | 2 |  |  |
| Sort Order | Long | 4 |  |  |

## Indexes

- PK_Purple Process Steps [PRIMARY KEY] [UNIQUE]
