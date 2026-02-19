# Form: Add and Edit Industry Sales

**Caption:** Add and Edit Industry Sales  
**Record Source:** IndustryLookupSales  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Industry Sales.txt`

## Controls (10)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Industry Label | Label | - |
| Industry ID | TextBox | Industry ID |
| Industry | TextBox | Industry |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY(Forms![Frm Add and Edit Industry Sales]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- NewRecord_Click
