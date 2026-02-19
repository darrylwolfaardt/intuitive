# Form: Edit Email Recipient List

**Caption:** Add and Edit Email Recipient List  
**Record Source:** Email Recipient List  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Edit Email Recipient List.txt`

## Controls (13)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Email Function Name Label | Label | - |
| Email Recipient Label | Label | - |
| DeleteRec | CommandButton | - |
| Email Recipient | TextBox | Email Recipient |
| Email Function Name | ComboBox | Email Function Name |
| Email Recipient ID | TextBox | Email Recipient ID |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY(Forms![Frm Edit Email Recipient List]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- Form_Close
- NewRecord_Click
