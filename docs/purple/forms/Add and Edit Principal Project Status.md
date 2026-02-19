# Form: Add and Edit Principal Project Status

**Caption:** Add and Edit Principal Project Status  
**Record Source:** PrincipalProjectStatus  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Principal Project Status.txt`

## Controls (18)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Status Label | Label | - |
| Label11 | Label | - |
| Label13 | Label | - |
| Label14 | Label | - |
| Label20 | Label | - |
| Principal Project Status ID | TextBox | Principal Project Status ID |
| Status | TextBox | Status |
| Active | CheckBox | Active |
| Last Modified By | TextBox | Last Modified By |
| Date Modified | TextBox | Date Modified |
| Sort Order | TextBox | Sort Order |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Principal Project Status]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- Form_BeforeUpdate
- NewRecord_Click
