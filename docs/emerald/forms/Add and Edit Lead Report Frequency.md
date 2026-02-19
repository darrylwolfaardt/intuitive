# Form: Add and Edit Lead Report Frequency

**Caption:** Add and Edit Lead Report Frequency  
**Record Source:** Lead Report Frequency LkUp  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\Frm Add and Edit Lead Report Frequency.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Lead Report Frequency Label | Label | - |
| Lead Report Frequency ID | TextBox | Lead Report Frequency ID |
| Lead Report Frequency | TextBox | Lead Report Frequency |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Lead Report Frequency]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
