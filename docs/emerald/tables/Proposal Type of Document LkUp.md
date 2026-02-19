# Table: Proposal Type of Document LkUp

**Primary Key:** Proposal

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Proposal Type of Document ID | Long | 4 | ✓ |  |
| Proposal Type of Document | Text | 255 |  |  |
| Proposal Document Definition | Memo | - |  |  |
| Proposal Max Production Time | Text | 255 |  |  |
| Proposal Max Turnaround Time | Text | 255 |  |  |
| Proposal or Tender | Long | 4 |  |  |
| Proposal Max TAT | Long | 4 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Proposal Type of Document LkUp$PrimaryKey [PRIMARY KEY] [UNIQUE]
