# Form: SubFrm VA Pack Audit Score Detail

**Caption:** Application Status History  
**Record Source:** Temp VA Pack Audit Score Detail  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\audit\Forms\SubFrm VA Pack Audit Score Detail.txt`

## Controls (12)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| VA Pack Audit Score Item Label | Label | - |
| VA Pack Audit Possible Score Label | Label | - |
| Label23 | Label | - |
| VA Pack Audit Score Template ID | TextBox | VA Pack Audit Score Template ID |
| VA Pack Audit Score Item | TextBox | VA Pack Audit Score Item |
| VA Pack Audit Possible Score | TextBox | VA Pack Audit Possible Score |
| VA Pack Audit Actual Score | TextBox | VA Pack Audit Actual Score |
| VA Pack Audit Score Sort Order | TextBox | VA Pack Audit Score Sort Order |
| TotalPossibleScore | TextBox | =Sum([VA Pack Audit Possible Score]) |
| TotalActualScore | TextBox | =Sum([VA Pack Audit Actual Score]) |

## Event Procedures

- VA_Pack_Audit_Actual_Score_BeforeUpdate
