# Form: Add and Edit Application Stages

**Caption:** Add and Edit Process Step  
**Record Source:** Application Stages  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit Application Stages.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Application Stage Label | Label | - |
| Stage Number Label | Label | - |
| Application Stage | TextBox | Application Stage |
| Stage Number | TextBox | Stage Number |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY(Forms![Frm Add and Edit Application Stages]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseForm_Click
- NewRecord_Click
- Stage_Number_BeforeUpdate
