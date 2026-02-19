# Form: Add and Edit Budget Status

**Caption:** Add and Edit Budget Status  
**Record Source:** MarketingBudgetStatus  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\topaz\Forms\Frm Add and Edit Budget Status.txt`

## Controls (15)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Status Label | Label | - |
| Label11 | Label | - |
| Sort Order Label | Label | - |
| Marketing Budget Status ID | TextBox | Marketing Budget Status ID |
| Status | TextBox | Status |
| DeleteRec | CommandButton | - |
| Active | CheckBox | Active |
| Sort Order | TextBox | Sort Order |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY(Forms![Frm Add and Edit Budget Status]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
