# Table: Purple Meeting Actions

**Primary Key:** Purple

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Purple Meeting Action ID | Long | 4 | ✓ |  |
| Date Created | DateTime | 8 |  |  |
| Principal Project Pillar ID | Long | 4 |  |  |
| Priority | Text | 255 |  |  |
| Department | Text | 255 |  |  |
| Action | Text | 255 |  |  |
| Due Date | DateTime | 8 |  |  |
| Date Completed | DateTime | 8 |  |  |

## Indexes

- Purple Meeting Actions$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Purple Meeting Actions$Principal Project Pillar ID
