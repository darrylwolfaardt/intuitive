# Form: Add and Edit BBBEE Pillar

**Caption:** Add and Edit BBBEE Pillar  
**Record Source:** BBBEE Pillar Sales LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit BBBEE Pillar.txt`

## Controls (12)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| BBBEE Pillar Description Label | Label | - |
| BBBEE Pillar Label | Label | - |
| BBBEE Pillar ID | TextBox | BBBEE Pillar ID |
| BBBEE Pillar Description | TextBox | BBBEE Pillar Description |
| BBBEE Pillar | TextBox | BBBEE Pillar |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY(Forms![Frm Add and Edit BBBEE Pillar]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- NewRecord_Click
