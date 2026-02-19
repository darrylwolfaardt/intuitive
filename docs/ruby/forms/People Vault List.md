# Form: People Vault List

**Caption:** People Practices - People Vault  
**Record Source:** Unbound  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm People Vault List.txt`

## Controls (33)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Calibri | Label | - |
| Calibri | CommandButton | - |
| Calibri | TextBox | - |
| Calibri | ListBox | - |
| Calibri | ComboBox | - |
| Image66 | Image | - |
| Label0 | Label | - |
| StrCriteria1 | TextBox | - |
| CriteriaCombo1 | ComboBox | - |
| PositionList | ListBox | - |
| Label9 | Label | - |
| Filter1 | ComboBox | - |
| Col1_Label | Label | - |
| Label11 | Label | - |
| ClearFilters | CommandButton | - |
| ReportMenu | CommandButton | - |
| PositionStatus | ListBox | - |
| Project Status Description_Label | Label | - |
| EditPosiiton | CommandButton | - |
| MaintenanceFunction | CommandButton | - |
| ViewOtherApplicants | CommandButton | - |
| PeopleInformation | CommandButton | - |
| DuplicateFunction | CommandButton | - |
| Label34 | Label | - |
| Option36 | OptionButton | - |
| Label37 | Label | - |
| Option38 | OptionButton | - |
| Label39 | Label | - |
| Option39 | OptionButton | - |
| Label40 | Label | - |
| People ID | TextBox | =[PositionList].[Column](1) |
| CopyApplications | CommandButton | - |
| CloseForm | CommandButton | - |

## Event Procedures

- ClearFilters_Click
- CloseForm_Click
- CopyApplications_Click
- CriteriaCombo1_AfterUpdate
- Dashboards_AfterUpdate
- DuplicateFunction_Click
- EditPosiiton_Click
- Filter1_AfterUpdate
- Form_Activate
- Form_Open
- MaintenanceFunction_Click
- PeopleInformation_Click
- PositionList_DblClick
- PositionList_KeyDown
- PositionStatus_AfterUpdate
- ReportMenu_Click
- StrCriteria1_AfterUpdate
- ViewOtherApplicants_Click
