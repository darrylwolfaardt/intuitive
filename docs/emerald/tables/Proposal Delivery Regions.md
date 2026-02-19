# Table: Proposal Delivery Regions

**Primary Key:** Delivery

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Delivery Region ID | Long | 4 | ✓ |  |
| Proposal ID | Long | 4 |  |  |
| Division ID | Long | 4 |  |  |
| Distribution Model ID | Long | 4 |  |  |
| Existing or New | Long | 4 |  |  |
| Delivery Location ID | Long | 4 |  |  |
| New Delivery Location | Text | 255 |  |  |
| Geographic Area | Text | 255 |  |  |

## Indexes

- Proposal Delivery Regions$Delivery Location ID
- Proposal Delivery Regions$Distribution Model ID
- Proposal Delivery Regions$Division ID
- Proposal Delivery Regions$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Proposal Delivery Regions$Proposal ID
