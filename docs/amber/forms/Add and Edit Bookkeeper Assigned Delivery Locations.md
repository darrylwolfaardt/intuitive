# Form: Add and Edit Bookkeeper Assigned Delivery Locations

**Caption:** Add and Edit Amber Distribution Models  
**Record Source:** BookkeeperAssignedDeliveryLocations  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\amber\Forms\Frm Add and Edit Bookkeeper Assigned Delivery Locations.txt`

## Controls (13)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Distribution Model ID Label | Label | - |
| Delivery Location ID Label | Label | - |
| Assigned Delivery Location ID | TextBox | Assigned Delivery Location ID |
| Username | ComboBox | Username |
| DeleteRec | CommandButton | - |
| Delivery Location ID | ComboBox | Delivery Location ID |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Bookkeeper Assigned Delivery Locations]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseForm_Click
- DeleteRec_Click
- NewRecord_Click
