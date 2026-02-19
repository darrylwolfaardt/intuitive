# Form: SubFrm Sales Brief Extra Sponsor Elements

**Caption:** Sales Brief Principal Contacts  
**Record Source:** Sales Brief Extra Sponsor Elements  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\SubFrm Sales Brief Extra Sponsor Elements.txt`

## Controls (24)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Sponsorship Amount Label | Label | - |
| Element Type Label | Label | - |
| Admin Fee Label | Label | - |
| Number of Entrepreneurs Label | Label | - |
| Once Off Payment Date Label | Label | - |
| Label35 | Label | - |
| Frequency of Payments Label | Label | - |
| Monthly Day of Month Label | Label | - |
| Payment Amount Label | Label | - |
| Sales Brief Extra Sponsor Elements ID | TextBox | Sales Brief Extra Sponsor Elements ID |
| Element Type | ComboBox | Element Type |
| DeleteRec | CommandButton | - |
| Sponsorship Amount | TextBox | Sponsorship Amount |
| Admin Fee | TextBox | Admin Fee |
| Number of Entrepreneurs | TextBox | Number of Entrepreneurs |
| Once Off Payment Date | TextBox | Once Off Payment Date |
| Sales Brief ID | TextBox | Sales Brief ID |
| BBBEE Pillar | ComboBox | BBBEE Pillar |
| Frequency of Payments | ComboBox | Frequency of Payments |
| Monthly Day of Month | TextBox | Monthly Day of Month |
| Payment Amount | TextBox | Payment Amount |
| TotalSponsorElement | TextBox | =Sum([Sponsorship Amount]) |

## Event Procedures

- BBBEE_Pillar_AfterUpdate
- DeleteRec_Click
- Element_Type_AfterUpdate
- Form_BeforeInsert
- Frequency_of_Payments_AfterUpdate
- Monthly_Day_of_Month_AfterUpdate
- Number_of_Entrepreneurs_AfterUpdate
- Once_Off_Payment_Date_AfterUpdate
- Payment_Amount_AfterUpdate
- Sponsorship_Amount_AfterUpdate
