# Form: Add and Edit Assessment Marker

**Caption:** Add and Edit Assessment Marker  
**Record Source:** AssessmentMarkerLookup  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\purple\Forms\Frm Add and Edit Assessment Marker.txt`

## Controls (13)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Assessment Marker Label | Label | - |
| Label11 | Label | - |
| Assessment Marker ID | TextBox | Assessment Marker ID |
| Assessment Marker | TextBox | Assessment Marker |
| DeleteRec | CommandButton | - |
| Active | CheckBox | Active |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Assessment Marker]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
