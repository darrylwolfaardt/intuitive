# Table: CompanyStatus

**Primary Key:** Company

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Company Status ID | Long | 4 | ✓ |  |
| Status | Text | 255 |  |  |
| Active | Boolean | 1 |  |  |
| Sort Order | Double | 8 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- CompanyStatus$PrimaryKey [PRIMARY KEY] [UNIQUE]
