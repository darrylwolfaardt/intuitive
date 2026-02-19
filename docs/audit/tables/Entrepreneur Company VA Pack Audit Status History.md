# Table: Entrepreneur Company VA Pack Audit Status History

**Primary Key:** Entrepreneur

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Entrepreneur Company VA Pack Audit Status History ID | Long | 4 | ✓ |  |
| Entrepreneur Company Principal Project ID | Long | 4 |  |  |
| VA Pack Audit Status ID | Long | 4 |  |  |
| Date VA Pack Audit Status Changed | DateTime | 8 |  |  |
| VA Pack Audit Status Changed By | Text | 255 |  |  |
| VA Pack Audit Score | Double | 8 |  |  |
| Status Note | Memo | - |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- PK_Entrepreneur Company VA Pack Audit Status History [PRIMARY KEY] [UNIQUE]
