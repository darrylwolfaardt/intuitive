# Form: Add and Edit Marketing Channel

**Caption:** Add and Edit Marketing Channel  
**Record Source:** Marketing Channel LookUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\topaz\Forms\Frm Add and Edit Marketing Channel.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Marketing Channel Label | Label | - |
| Marketing Channel ID | TextBox | Marketing Channel ID |
| Marketing Channel | TextBox | Marketing Channel |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Marketing Channel]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
