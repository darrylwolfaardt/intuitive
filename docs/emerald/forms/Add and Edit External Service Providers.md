# Form: Add and Edit External Service Providers

**Caption:** Add and Edit External Service Providers  
**Record Source:** External Service Providers LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit External Service Providers.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| External Service Providers Label | Label | - |
| External Service Providers ID | TextBox | External Service Providers ID |
| External Service Providers | TextBox | External Service Providers |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit External Service Providers]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
