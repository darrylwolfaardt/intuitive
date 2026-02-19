# Form: Add and Edit Users

**Caption:** Add and Edit Users  
**Record Source:** DatabaseUsersRuby  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit Users.txt`

## Controls (25)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Lead Type Label | Label | - |
| Label13 | Label | - |
| Label14 | Label | - |
| Label17 | Label | - |
| Label18 | Label | - |
| First Name Label | Label | - |
| Surname Label | Label | - |
| Email Label | Label | - |
| User ID | TextBox | User ID |
| Username | TextBox | Username |
| Last Modified By | TextBox | Last Modified By |
| Date Modified | TextBox | Date Modified |
| LEVEL | ComboBox | LEVEL |
| User Password | TextBox | User Password |
| First Name | TextBox | First Name |
| Surname | TextBox | Surname |
| Email | TextBox | Email |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Users]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |
| Label29 | Label | - |

## Event Procedures

- CloseForm_Click
- Form_BeforeUpdate
- NewRecord_Click
