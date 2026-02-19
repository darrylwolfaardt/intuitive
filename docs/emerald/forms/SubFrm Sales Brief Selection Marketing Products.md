# Form: SubFrm Sales Brief Selection Marketing Products

**Caption:** Sales Brief Finance Product Fees  
**Record Source:** Sales Brief Selection Marketing Products  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\SubFrm Sales Brief Selection Marketing Products.txt`

## Controls (13)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Product ID Label | Label | - |
| Finance Product Sponsorship AmountLabel | Label | - |
| BBBEE Pillar Label | Label | - |
| Sales Brief Selection Marketing ID | TextBox | Sales Brief Selection Marketing ID |
| Product ID | ComboBox | Product ID |
| Sales Brief ID | TextBox | Sales Brief ID |
| DeleteRec | CommandButton | - |
| Sponsorship Amount | TextBox | Sponsorship Amount |
| Sales Brief Selection Marketing Products ID | TextBox | Sales Brief Selection Marketing Products ID |
| BBBEE Pillar | ComboBox | BBBEE Pillar |
| GrandTotalProgrammeFee | TextBox | =Sum([Sponsorship Amount]) |

## Event Procedures

- BBBEE_Pillar_AfterUpdate
- DeleteRec_Click
- Form_AfterInsert
- Form_AfterUpdate
- Product_ID_AfterUpdate
- Sponsorship_Amount_AfterUpdate
