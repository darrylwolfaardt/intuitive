# Table: Temp Investigation Process Evidence

**Primary Key:** ID

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| ID | Long | 4 |  | ✓ |
| People Disciplinary Investigation Process Evidence ID | Long | 4 |  |  |
| People Disciplinary Investigation Process ID | Long | 4 |  |  |
| Evidence | Text | 255 |  |  |
| Evidence Location | Text | 255 |  |  |
| Delete it | Boolean | 1 |  |  |

## Indexes

- DIP ID
- ID
- People Disciplinary Investigation Process ID
- PrimaryKey [PRIMARY KEY] [UNIQUE]
