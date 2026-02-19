# Form: Add and Edit Delivery Location Sales

**Caption:** Add and Edit Delivery Location  
**Record Source:** Delivery Locations Sales  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Delivery Location Sales.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Delivery Location Label | Label | - |
| Delivery Location ID | TextBox | Delivery Location ID |
| DeleteRec | CommandButton | - |
| Delivery Location | TextBox | Delivery Location |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY(Forms![Frm Add and Edit Delivery Location Sales]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
