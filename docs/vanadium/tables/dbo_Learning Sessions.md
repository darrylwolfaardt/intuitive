# Table: dbo_Learning Sessions

**Primary Key:** Learning

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Learning Session ID | Long | 4 | ✓ |  |
| Session Type | Text | 255 |  |  |
| Session Name | Text | 255 |  |  |
| Number | Long | 4 |  |  |
| Hours | Currency | 8 |  |  |
| Sort Order | Long | 4 |  |  |

## Indexes

- PK_Learning Sessions [PRIMARY KEY] [UNIQUE]
