# Form: SubFrm Principal Project Pillar Sub Products

**Caption:** Principal Project Pillar Sponsor Elements  
**Record Source:** Principal Project Pillar Sub Products  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\gateway\Forms\SubFrm Principal Project Pillar Sub Products.txt`

## Controls (14)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Sponsorship Amount Label | Label | - |
| Sub Product ID Label | Label | - |
| Number of Entrepreneurs Label | Label | - |
| Frequency of Payments Label | Label | - |
| Sub Product ID | ComboBox | Sub Product ID |
| DeleteRec | CommandButton | - |
| Sponsorship Amount | TextBox | Sponsorship Amount |
| Number of Entrepreneurs | TextBox | Number of Entrepreneurs |
| Frequency | ComboBox | Frequency |
| Principal Project Pillar ID | TextBox | Principal Project Pillar ID |
| Principal Project Pillar Sub Product ID | TextBox | Principal Project Pillar Sub Product ID |
| TotalSponsorElement | TextBox | =Sum([Sponsorship Amount]) |

## Event Procedures

- DeleteRec_Click
- Form_BeforeInsert
