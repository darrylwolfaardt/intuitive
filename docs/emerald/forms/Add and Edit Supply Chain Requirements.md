# Form: Add and Edit Supply Chain Requirements

**Caption:** Add and Edit Supply Chain Requirements  
**Record Source:** Supply Chain Requirements LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Supply Chain Requirements.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Supply Chain Requirement Label | Label | - |
| Supply Chain Requirement ID | TextBox | Supply Chain Requirement ID |
| Supply Chain Requirement | TextBox | Supply Chain Requirement |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Supply Chain Requirements]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
