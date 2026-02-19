# Form: Add and Edit Distribution Model

**Caption:** Add and Edit Division  
**Record Source:** Distribution Models  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Distribution Model.txt`

## Controls (15)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Distribution Model Label | Label | - |
| Label11 | Label | - |
| Distribution Model Code Label | Label | - |
| Distribution Model ID | TextBox | Distribution Model ID |
| Distribution Model | TextBox | Distribution Model |
| DeleteRec | CommandButton | - |
| Active | CheckBox | Active |
| Distribution Model Code | TextBox | Distribution Model Code |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Distribution Model]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
