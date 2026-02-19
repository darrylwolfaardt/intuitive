# Form: Onboarding List

**Caption:** People Practices - Onboarding  
**Record Source:** Unbound  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm Onboarding List.txt`

## Controls (32)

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
| ApplicantList | ListBox | - |
| Label9 | Label | - |
| Filter1 | ComboBox | - |
| Col1_Label | Label | - |
| Label11 | Label | - |
| ClearFilters | CommandButton | - |
| ReportMenu | CommandButton | - |
| ApplicationStatus | ListBox | - |
| ApplicationStatus_Label | Label | - |
| EditEmployee | CommandButton | - |
| MaintenanceFunction | CommandButton | - |
| PeopleInformation | CommandButton | - |
| DuplicateFunction | CommandButton | - |
| Label34 | Label | - |
| Option36 | OptionButton | - |
| Label37 | Label | - |
| Option38 | OptionButton | - |
| Label39 | Label | - |
| Option39 | OptionButton | - |
| Label40 | Label | - |
| PrintPreAppointmentPack | CommandButton | - |
| People ID | TextBox | =[ApplicantList].[Column](1) |
| CloseForm | CommandButton | - |

## Event Procedures

- ApplicantList_DblClick
- ApplicantList_KeyDown
- ApplicationStatus_AfterUpdate
- ClearFilters_Click
- CloseForm_Click
- CriteriaCombo1_AfterUpdate
- Dashboards_AfterUpdate
- DuplicateFunction_Click
- EditEmployee_Click
- Filter1_AfterUpdate
- Form_Activate
- Form_Open
- MaintenanceFunction_Click
- PeopleInformation_Click
- PrintPreAppointmentPack_Click
- ReportMenu_Click
- StrCriteria1_AfterUpdate
