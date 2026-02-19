# Table: Proposal Appendices

**Primary Key:** Proposal

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Proposal Appendices ID | Long | 4 | ✓ |  |
| Proposal ID | Long | 4 |  |  |
| Appendix ID | Text | 255 |  |  |

## Indexes

- Proposal Appendices$Appendix ID
- Proposal Appendices$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Proposal Appendices$Proposal ID
