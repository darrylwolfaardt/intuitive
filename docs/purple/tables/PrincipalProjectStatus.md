# Table: PrincipalProjectStatus

**Primary Key:** Principal

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Principal Project Status ID | Long | 4 | ✓ |  |
| Status | Text | 255 |  |  |
| Active | Boolean | 1 |  |  |
| Sort Order | Long | 4 |  |  |
| Last Modified By | Text | 255 |  |  |
| Date Modified | DateTime | 8 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- PrincipalProjectStatus$PrimaryKey [PRIMARY KEY] [UNIQUE]
