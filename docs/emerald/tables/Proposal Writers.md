# Table: Proposal Writers

**Primary Key:** Proposal

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Proposal Writers ID | Long | 4 | ✓ |  |
| Proposal ID | Long | 4 |  |  |
| Writer Role | Text | 255 | ✓ |  |
| Writer Role Other | Text | 255 |  |  |
| Writer Name | Text | 255 |  |  |
| Writer Name Other | Text | 255 |  |  |

## Indexes

- PK_Proposal Writers [PRIMARY KEY] [UNIQUE]
