# Form: Add and Edit Expected Payment Frequency

**Caption:** Add and Edit Expected Payment Frequency  
**Record Source:** ExpectedPaymentFrequencyLookup  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Expected Payment Frequency.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Expected Payment Frequency Label | Label | - |
| Expected Payment Frequency ID | TextBox | Expected Payment Frequency ID |
| Expected Payment Frequency | TextBox | Expected Payment Frequency |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Expected Payment Frequency]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
