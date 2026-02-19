# Form: Add and Edit Bookkeeping Transactions

**Caption:** Add and Edit Bookkeeping Transactions  
**Record Source:** Bookkeeping Transactions LookUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Bookkeeping Transactions.txt`

## Controls (12)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Division Label | Label | - |
| Bookkeeping Transactions ID | TextBox | Bookkeeping Transactions ID |
| Bookkeeping Transactions | TextBox | Bookkeeping Transactions |
| DeleteRec | CommandButton | - |
| Grp | TextBox | Grp |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Bookkeeping Transactions]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
