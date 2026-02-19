# Table: CountryLookup

**Primary Key:** Country

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Country ID | Long | 4 | ✓ |  |
| Country | Text | 255 |  | ✓ |
| Country Code | Text | 255 |  |  |
| Active | Boolean | 1 |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |

## Indexes

- CountryLookup$Country Code
- CountryLookup$Country ID
- CountryLookup$PrimaryKey [PRIMARY KEY] [UNIQUE]
