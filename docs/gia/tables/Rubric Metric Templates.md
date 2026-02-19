# Table: Rubric Metric Templates

**Primary Key:** Rubric

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Rubric Metric Template ID | Long | 4 | ✓ |  |
| Rubric ID | Long | 4 |  |  |
| Metric ID | Long | 4 |  |  |
| Metric Weight | Double | 8 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- Rubric Metric Templates$Application Status ID
- Rubric Metric Templates$Job Code Application Step ID
- Rubric Metric Templates$Job ID
- Rubric Metric Templates$PrimaryKey [PRIMARY KEY] [UNIQUE]
