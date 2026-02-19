# Table: Proposal Time Tracking

**Primary Key:** Proposal

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Proposal Time Tracking ID | Long | 4 | ✓ |  |
| Proposal ID | Long | 4 |  |  |
| Time Tracking Date | DateTime | 8 |  |  |
| Time Tracking Time | Long | 4 |  |  |
| Time Tracking Description | Text | 255 |  |  |

## Indexes

- PK_Proposal Time Tracking ID [PRIMARY KEY] [UNIQUE]
