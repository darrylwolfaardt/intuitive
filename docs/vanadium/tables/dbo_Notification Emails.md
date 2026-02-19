# Table: dbo_Notification Emails

**Primary Key:** ID

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| ID | Long | 4 | ✓ | ✓ |
| Channel Partner Notification Email | Long | 4 |  |  |
| Channel Partner Email Subject | Long | 4 |  |  |
| Channel Partner Email Body | Text | 255 |  |  |
| Price List Notification Email | Text | 255 |  |  |
| Price List Email Subject | Text | 255 |  |  |
| Price List Email Body | Text | 255 |  |  |
| Solutions Architect Notification Email | Text | 255 |  |  |
| Solutions Architect Email Subject | Text | 255 |  |  |
| Solutions Architect Email Body | Text | 255 |  |  |
| Proposal Writer Notification Email | Text | 255 |  |  |
| Proposal Writer Email Subject | Text | 255 |  |  |
| Proposal Writer Email Body | Text | 255 |  |  |

## Indexes

- PK_Notification Emails [PRIMARY KEY] [UNIQUE]
