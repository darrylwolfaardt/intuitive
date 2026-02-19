# Form: Add and Edit Areas of Operation

**Caption:** Add and Edit Areas of Operation  
**Record Source:** AreasofOperationLookup  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Areas of Operation.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Area of Operation Label | Label | - |
| Area of Operation ID | TextBox | Area of Operation ID |
| Area of Operation | TextBox | Area of Operation |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Areas of Operation]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
