# Form: Add and Edit Style Questions Weighting

**Caption:** Add and Edit Style Questions Weighting  
**Record Source:** Style Questions and Weighting  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Style Questions Weighting.txt`

## Controls (16)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Style Name Label | Label | - |
| Option Description Label | Label | - |
| Weighting Label | Label | - |
| Option Number Label | Label | - |
| Style Question ID | TextBox | Style Question ID |
| Style Name | TextBox | Style Name |
| Weighting | TextBox | Weighting |
| Option Number | TextBox | Option Number |
| Option Description | TextBox | Option Description |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Style Questions Weighting]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- Form_BeforeUpdate
- NewRecord_Click
