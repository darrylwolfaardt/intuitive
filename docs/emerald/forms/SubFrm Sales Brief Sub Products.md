# Form: SubFrm Sales Brief Sub Products

**Caption:** Sales Brief Sub Products  
**Record Source:** Sales Brief Sub Products  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\SubFrm Sales Brief Sub Products.txt`

## Controls (16)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Sub Product ID Label | Label | - |
| Finance Product Sponsorship AmountLabel | Label | - |
| BBBEE Pillar Label | Label | - |
| Number of Entrepreneurs Label | Label | - |
| Frequency Label | Label | - |
| Sales Brief Sub Product ID | TextBox | Sales Brief Sub Product ID |
| Sub Product ID | ComboBox | Sub Product ID |
| Sales Brief ID | TextBox | Sales Brief ID |
| DeleteRec | CommandButton | - |
| Sponsorship Amount | TextBox | Sponsorship Amount |
| BBBEE Pillar | ComboBox | BBBEE Pillar |
| Number of Entrepreneurs | TextBox | Number of Entrepreneurs |
| Frequency | ComboBox | Frequency |
| GrandTotalSubProgrammeFee | TextBox | =Sum([Sponsorship Amount]) |

## Event Procedures

- BBBEE_Pillar_AfterUpdate
- DeleteRec_Click
- Form_AfterInsert
- Number_of_Entrepreneurs_AfterUpdate
- Sponsorship_Amount_AfterUpdate
- Sub_Product_ID_AfterUpdate
