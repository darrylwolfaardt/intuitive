# Table: MarketingCampaignStatus

**Primary Key:** Marketing

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Marketing Campaign Status ID | Long | 4 | ✓ |  |
| Status | Text | 255 |  |  |
| Active | Boolean | 1 |  |  |
| Sort Order | Double | 8 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- MarketingCampaignStatus$PrimaryKey [PRIMARY KEY] [UNIQUE]
