# Table: Sales Brief Principal Referral Contacts

**Primary Key:** Principal

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Principal Referral Contact ID | Long | 4 | ✓ |  |
| Sales Brief ID | Long | 4 |  |  |
| Principal Contact First Name | Text | 255 |  |  |
| Principal Contact Surname | Text | 255 |  |  |
| Principal Contact EOI Business Name | Text | 255 |  |  |
| Principal Contact Email | Text | 255 |  |  |
| Principal Contact Telephone Number | Text | 255 |  |  |

## Indexes

- Sales Brief Principal Referral Contacts$PrimaryKey [PRIMARY KEY] [UNIQUE]
- Sales Brief Principal Referral Contacts$Sales Brief ID
