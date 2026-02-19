# Form: Add and Edit On Boarding Recipients

**Caption:** Add and Edit CV Not Suitable Reason  
**Record Source:** On Boarding Form Recipients  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit On Boarding Recipients.txt`

## Controls (17)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| CV Not Suitable Reason Label | Label | - |
| On Boarding Recipient Type Label | Label | - |
| Label21 | Label | - |
| On Boarding Recipient ID | TextBox | On Boarding Recipient ID |
| On Boarding Recipient Email | TextBox | On Boarding Recipient Email |
| DeleteRec | CommandButton | - |
| Option40 | OptionButton | - |
| Label41 | Label | - |
| Option38 | OptionButton | - |
| Label39 | Label | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit On Boarding Recipients]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseForm_Click
- DeleteRec_Click
- NewRecord_Click
