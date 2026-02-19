# Form: Add and Edit Delivery Location

**Caption:** Add and Edit Delivery Location  
**Record Source:** Delivery Locations  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Delivery Location.txt`

## Controls (27)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Delivery Location Label | Label | - |
| Label11 | Label | - |
| Region_Label | Label | - |
| Delivery Location Code Label | Label | - |
| Distribution Model ID Label | Label | - |
| Companies Target Label | Label | - |
| Raizcorpossibles Target Label | Label | - |
| Label28 | Label | - |
| Manager Username Label | Label | - |
| Delivery Location ID | TextBox | Delivery Location ID |
| Delivery Location | TextBox | Delivery Location |
| DeleteRec | CommandButton | - |
| Active | CheckBox | Active |
| Region | TextBox | Region |
| Delivery Location Code | TextBox | Delivery Location Code |
| Distribution Model ID | ComboBox | Distribution Model ID |
| Companies Target | TextBox | Companies Target |
| Raizcorpossibles Target | TextBox | Raizcorpossibles Target |
| Default Bookkeeper | ComboBox | Default Bookkeeper |
| Manager Username | ComboBox | Manager Username |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY(Forms![Frm Add and Edit Delivery Location]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- Form_BeforeUpdate
- NewRecord_Click
