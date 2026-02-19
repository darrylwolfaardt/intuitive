# Form: Add and Edit Unqualified Reason

**Caption:** Add and Edit Unqualified Reason  
**Record Source:** UnqualifiedReason  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Unqualified Reason.txt`

## Controls (19)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Unqualified Reason Label | Label | - |
| Label11 | Label | - |
| Label13 | Label | - |
| Label14 | Label | - |
| Unqualified Text for External Use Label | Label | - |
| Unqualified Reason ID | TextBox | Unqualified Reason ID |
| Unqualified Reason | TextBox | Unqualified Reason |
| DeleteRec | CommandButton | - |
| Active | CheckBox | Active |
| Last Modified By | TextBox | Last Modified By |
| Date Modified | TextBox | Date Modified |
| Unqualified Text for External Use | TextBox | Unqualified Text for External Use |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Unqualified Reason]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- Form_BeforeUpdate
- NewRecord_Click
