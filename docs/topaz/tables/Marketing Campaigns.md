# Table: Marketing Campaigns

**Primary Key:** Marketing

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Marketing Campaign ID | Long | 4 | ✓ |  |
| Marketing Campaign | Text | 255 |  |  |
| Principal Project ID | Long | 4 |  |  |
| Job Number | Text | 255 |  |  |
| Marketing Campaign Category | Text | 255 |  |  |
| Marketing Campaign Status ID | Long | 4 |  |  |
| Notes | Text | 255 |  |  |

## Indexes

- Marketing Campaigns$Marketing Campaign Status ID
- Marketing Campaigns$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Marketing Campaigns$Principal Project ID
