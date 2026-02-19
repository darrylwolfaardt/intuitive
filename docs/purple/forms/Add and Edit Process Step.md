# Form: Add and Edit Process Step

**Caption:** Add and Edit Process Step  
**Record Source:** ProcessStep  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Process Step.txt`

## Controls (18)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Process Step Label | Label | - |
| Label13 | Label | - |
| Label14 | Label | - |
| Label18 | Label | - |
| Label23 | Label | - |
| Process Step | TextBox | Process Step |
| DeleteRec | CommandButton | - |
| Last Modified By | TextBox | Last Modified By |
| Date Modified | TextBox | Date Modified |
| Step Number | TextBox | Step Number |
| Phase | TextBox | Phase |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Process Step]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- Form_BeforeUpdate
- NewRecord_Click
