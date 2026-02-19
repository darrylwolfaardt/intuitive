# Form: Add and Edit Invoice Day

**Caption:** Add and Edit Distribution Model Type  
**Record Source:** Invoice Day LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Invoice Day.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Invoice Day Label | Label | - |
| Invoice Day ID | TextBox | Invoice Day ID |
| DeleteRec | CommandButton | - |
| Invoice Day | TextBox | Invoice Day |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Invoice Day]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
