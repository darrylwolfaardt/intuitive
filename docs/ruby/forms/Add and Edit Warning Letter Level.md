# Form: Add and Edit Warning Letter Level

**Caption:** Add and Edit Warning Letter Level  
**Record Source:** Warning Letter Level LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit Warning Letter Level.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Warning Letter Level Label | Label | - |
| Warning Letter Level ID | TextBox | Warning Letter Level ID |
| Warning Letter Level | TextBox | Warning Letter Level |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Warning Letter Level]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseForm_Click
- DeleteRec_Click
- NewRecord_Click
