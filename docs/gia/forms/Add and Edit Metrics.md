# Form: Add and Edit Metrics

**Caption:** Metric List  
**Record Source:** SELECT [Metric ID], [Metric], [Metric Description], [Default Metric], [Sort Order] FROM Metrics;  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\gia\Forms\Frm Add and Edit Metrics.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Tahoma | Label | - |
| Tahoma | CommandButton | - |
| Tahoma | TextBox | - |
| Tahoma | ListBox | - |
| Tahoma | ComboBox | - |
| Label76 | Label | - |
| SubFrm Metrics | Subform | - |
| StrCriteria1 | TextBox | - |
| StrCriteria1 Label | Label | - |
| ClearFilters | CommandButton | - |
| CloseForm | CommandButton | - |

## Subforms

- SubFrm

## Event Procedures

- ClearFilters_Click
- CloseFOrm_Click
- StrCriteria1_AfterUpdate
