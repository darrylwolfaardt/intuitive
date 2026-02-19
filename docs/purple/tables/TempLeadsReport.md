# Table: TempLeadsReport

**Primary Key:** ID

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| ID | Long | 4 |  | ✓ |
| Date Record Created | DateTime | 8 |  |  |
| Termination Reason | Text | 255 |  |  |
| Entrepreneur ID | Long | 4 |  |  |
| Personal Audit Score | Long | 4 |  |  |
| Personal Audit Results | Text | 255 |  |  |
| Urgency Results | Text | 255 |  |  |
| Style Questionnaire Score | Long | 4 |  |  |
| Style Questionnaire Results | Text | 255 |  |  |
| Blue Heart Score Calculated | Long | 4 |  |  |
| Digital Comodities | Memo | - |  |  |
| SharePoint Link | Text | 255 |  |  |
| Date Modified | DateTime | 8 |  |  |
| DateFrom | DateTime | 8 |  |  |
| DateTo | DateTime | 8 |  |  |
| Entrepreneurial Assessment Results | Long | 4 |  |  |
| Status | Long | 4 |  |  |
| SharePoint Status | Text | 255 |  |  |

## Indexes

- Entrepreneur ID
- PrimaryKey [PRIMARY KEY] [UNIQUE]
