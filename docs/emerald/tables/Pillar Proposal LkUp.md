# Table: Pillar Proposal LkUp

**Primary Key:** Pillar

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Pillar ID | Long | 4 | ✓ |  |
| Division ID | Long | 4 |  |  |
| Pillar Description | Text | 255 |  |  |
| Pillar | Text | 255 |  | ✓ |

## Indexes

- Pillar Proposal LkUp$Division ID
- Pillar Proposal LkUp$PrimaryKey [PRIMARY KEY] [UNIQUE]
