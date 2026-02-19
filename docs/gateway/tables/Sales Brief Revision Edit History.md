# Table: Sales Brief Revision Edit History

**Primary Key:** Sales

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Sales Brief Edit ID | Long | 4 | ✓ |  |
| Sales Brief ID | Long | 4 |  |  |
| Field Modified | Text | 255 |  |  |
| Modified By | Text | 255 |  |  |
| Date Modified | DateTime | 8 |  |  |

## Indexes

- Sales Brief Revision Edit History$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Sales Brief Revision Edit History$Sales Brief ID
