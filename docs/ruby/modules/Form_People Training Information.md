# Module: Form_People Training Information

**Type:** Form  
**Lines of Code:** 327  
**Source:** `ms_access_files\ruby\Forms\Frm People Training Information.txt`

## Dependencies

**Module Dependencies:**
- RecSet
- Actdatabase

**Tables Accessed:**
- People
- End
- Badge

**Forms Referenced:**
- Frm

## Procedures

### AddBadge_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** AddBadge_Click

### AddEnrichmentTraining_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** AddEnrichmentTraining_Click

### AddQualificationCertification_Click

**Type:** Private Sub  
**Lines:** 4  

**Calls:** AddQualificationCertification_Click

### AddTrainingModule_Click

**Type:** Private Sub  
**Lines:** 8  

**Calls:** AddTrainingModule_Click

### BadgesList_KeyDown

**Type:** Private Sub  
**Lines:** 15  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** BadgesList_KeyDown

### CloseForm_Click

**Type:** Private Sub  
**Lines:** 31  

**Calls:** CloseForm_Click, IsLoaded

**Complexity Notes:**
- ⚠️ Contains GoTo statements
- ⚠️ High branching (6 If statements)

### EnrichmentTrainingList_DblClick

**Type:** Private Sub  
**Lines:** 33  
**Parameters:** `Cancel As Integer`  

**Calls:** Fields, OpenRecordset, EnrichmentTrainingList_DblClick

### EnrichmentTrainingList_KeyDown

**Type:** Private Sub  
**Lines:** 14  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** EnrichmentTrainingList_KeyDown

### Form_Activate

**Type:** Private Sub  
**Lines:** 3  

**Calls:** Form_Activate

### Form_Load

**Type:** Private Sub  
**Lines:** 8  

**Calls:** Form_Load

### Form_Open

**Type:** Private Sub  
**Lines:** 3  
**Parameters:** `Cancel As Integer`  

**Calls:** Form_Open

### PrintDevelopmentJourney_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** PrintDevelopmentJourney_Click

### PrintSummary_Click

**Type:** Private Sub  
**Lines:** 3  

**Calls:** PrintSummary_Click

### QualificationsCertificationsList_DblClick

**Type:** Private Sub  
**Lines:** 32  
**Parameters:** `Cancel As Integer`  

**Calls:** Fields, QualificationsCertificationsList_DblClick, OpenRecordset

### QualificationsCertificationsList_KeyDown

**Type:** Private Sub  
**Lines:** 14  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** QualificationsCertificationsList_KeyDown

### TrainingModuleList_DblClick

**Type:** Private Sub  
**Lines:** 102  
**Parameters:** `Cancel As Integer`  

**Calls:** TrainingModuleList_DblClick, Fields, OpenRecordset, Column

**Complexity Notes:**
- ⚠️ High branching (8 If statements)
- ⚠️ Large procedure (102 lines)

### TrainingModuleList_KeyDown

**Type:** Private Sub  
**Lines:** 18  
**Parameters:** `KeyCode As Integer, Shift As Integer`  

**Calls:** Column, TrainingModuleList_KeyDown

