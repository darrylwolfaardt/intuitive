# Table: Entrepreneur Company Monthly Billings

**Primary Key:** Entrepreneur

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Entrepreneur Company Billings ID | Long | 4 | ✓ |  |
| Billing Date | DateTime | 8 |  |  |
| Entrepreneur Company Principal Project ID | Long | 4 |  |  |
| Principal Project Pillar ID | Long | 4 |  |  |
| Billing Amount | Double | 8 |  |  |
| Billing Description | Text | 255 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Entrepreneur Company Monthly Billings$Entrepreneur Company Princ
- Entrepreneur Company Monthly Billings$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Entrepreneur Company Monthly Billings$Principal Project Pillar I
