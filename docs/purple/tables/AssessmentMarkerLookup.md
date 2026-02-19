# Table: AssessmentMarkerLookup

**Primary Key:** Assessment

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Assessment Marker ID | Long | 4 | ✓ |  |
| Assessment Marker | Text | 255 |  |  |
| Active | Boolean | 1 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- AssessmentMarkerLookup$PrimaryKey [PRIMARY KEY] [UNIQUE]
