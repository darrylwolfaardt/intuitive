# Form: SubFrm Principal Project Pillar Sponsor Elements

**Caption:** Principal Project Pillar Sponsor Elements  
**Record Source:** Principal Project Pillar Sponsor Elements  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\gateway\Forms\SubFrm Principal Project Pillar Sponsor Elements.txt`

## Controls (22)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Sponsorship Amount Label | Label | - |
| Element Type Label | Label | - |
| Admin Fee Label | Label | - |
| Number of Entrepreneurs Label | Label | - |
| Once Off Payment Date Label | Label | - |
| Frequency of Payments Label | Label | - |
| Monthly Day of Month Label | Label | - |
| Payment Amount Label | Label | - |
| Principal Project Pillar ID | TextBox | Principal Project Pillar ID |
| Principal Project Pillar Sponsor Element ID | TextBox | Principal Project Pillar Sponsor Element ID |
| Element Type | ComboBox | Element Type |
| DeleteRec | CommandButton | - |
| Sponsorship Amount | TextBox | Sponsorship Amount |
| Admin Fee | TextBox | Admin Fee |
| Number of Entrepreneurs | TextBox | Number of Entrepreneurs |
| Once Off Payment Date | TextBox | Once Off Payment Date |
| Frequency of Payments | ComboBox | Frequency of Payments |
| Monthly Day of Month | TextBox | Monthly Day of Month |
| Payment Amount | TextBox | Payment Amount |
| TotalSponsorElement | TextBox | =Sum([Sponsorship Amount]) |

## Event Procedures

- DeleteRec_Click
- Element_Type_AfterUpdate
- Form_BeforeInsert
- Sponsorship_Amount_AfterUpdate
