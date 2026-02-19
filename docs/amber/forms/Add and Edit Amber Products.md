# Form: Add and Edit Amber Products

**Caption:** Add and Edit Amber Products  
**Record Source:** Amber Products  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\amber\Forms\Frm Add and Edit Amber Products.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Product ID Label | Label | - |
| Amber Products ID | TextBox | Amber Products ID |
| Product ID | ComboBox | Product ID |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Amber Products]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseForm_Click
- DeleteRec_Click
- NewRecord_Click
