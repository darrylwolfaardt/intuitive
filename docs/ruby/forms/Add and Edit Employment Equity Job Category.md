# Form: Add and Edit Employment Equity Job Category

**Caption:** Add and Edit Employment Equity Job Category  
**Record Source:** Employment Equity Job Categories  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Add and Edit Employment Equity Job Category.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Regret Reason Label | Label | - |
| EE Job Category ID | TextBox | EE Job Category ID |
| Employment Equity Job Category | TextBox | Employment Equity Job Category |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Employment Equity Job Category]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseForm_Click
- DeleteRec_Click
- NewRecord_Click
