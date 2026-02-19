# Form: Add and Edit Pay Point

**Caption:** Add and Edit Pay Point  
**Record Source:** Pay Points  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit Pay Point.txt`

## Controls (13)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Pay Point Label | Label | - |
| Label11 | Label | - |
| Pay Point ID | TextBox | Pay Point ID |
| Pay Point | TextBox | Pay Point |
| DeleteRec | CommandButton | - |
| Active | CheckBox | Active |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Pay Point]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseForm_Click
- DeleteRec_Click
- NewRecord_Click
