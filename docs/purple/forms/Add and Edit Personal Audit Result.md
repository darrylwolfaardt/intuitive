# Form: Add and Edit Personal Audit Result

**Caption:** Add and Edit Personal Audit Result  
**Record Source:** PersonalAuditResultLookup  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Personal Audit Result.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Personal Audit Result Label | Label | - |
| Personal Audit Result ID | TextBox | Personal Audit Result ID |
| Personal Audit Result | TextBox | Personal Audit Result |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Personal Audit Result]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
