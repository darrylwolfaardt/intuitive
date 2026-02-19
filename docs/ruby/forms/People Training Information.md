# Form: People Training Information

**Caption:** People Training Information  
**Record Source:** People  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\Frm People Training Information.txt`

## Controls (22)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Calibri | Label | - |
| Calibri | CommandButton | - |
| Calibri | TextBox | - |
| Calibri | ListBox | - |
| Calibri | ComboBox | - |
| Calibri | ToggleButton | - |
| People ID | TextBox | People ID |
| Text343 | TextBox | =[Forms]![Frm Add and Edit Employee]![First Name] & \ |
| Job ID | TextBox | =[Forms]![Frm People Vault List]![PositionList].[Column](2) |
| TrainingModuleList | ListBox | - |
| AddTrainingModule | CommandButton | - |
| EnrichmentTrainingList | ListBox | - |
| AddEnrichmentTraining | CommandButton | - |
| QualificationsCertificationsList | ListBox | - |
| AddQualificationCertification | CommandButton | - |
| BadgesList | ListBox | - |
| AddBadge | CommandButton | - |
| Text359 | Label | - |
| SubFrm People Training Summary | Subform | - |
| PrintSummary | CommandButton | - |
| PrintDevelopmentJourney | CommandButton | - |
| CloseForm | CommandButton | - |

## Subforms

- SubFrm

## Event Procedures

- AddBadge_Click
- AddEnrichmentTraining_Click
- AddQualificationCertification_Click
- AddTrainingModule_Click
- BadgesList_KeyDown
- CloseForm_Click
- EnrichmentTrainingList_DblClick
- EnrichmentTrainingList_KeyDown
- Form_Activate
- Form_Load
- Form_Open
- PrintDevelopmentJourney_Click
- PrintSummary_Click
- QualificationsCertificationsList_DblClick
- QualificationsCertificationsList_KeyDown
- TrainingModuleList_DblClick
- TrainingModuleList_KeyDown
