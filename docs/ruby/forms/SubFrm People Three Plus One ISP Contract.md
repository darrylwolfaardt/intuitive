# Form: SubFrm People Three Plus One ISP Contract

**Caption:** People Probation Interview Action Items  
**Record Source:** People Three Plus One ISP Contract  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\ruby\Forms\SubFrm People Three Plus One ISP Contract.txt`

## Controls (18)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Key Performance Area Label | Label | - |
| KPA Weighting Label | Label | - |
| Key Performance Indicator Label | Label | - |
| KPI Weighting Label | Label | - |
| KPI Score Label | Label | - |
| Calculated Score Label | Label | - |
| People Three Plus One ID | TextBox | People Three Plus One ID |
| People ISP Contract ID | TextBox | People ISP Contract ID |
| KPA Weighting | TextBox | KPA Weighting |
| DeleteRec | CommandButton | - |
| Key Performance Indicator | TextBox | Key Performance Indicator |
| KPI Weighting | TextBox | KPI Weighting |
| KPI Score | TextBox | KPI Score |
| Key Performance Area | ComboBox | Key Performance Area |
| Calculated Score | TextBox | =IIf([KPI Weighting]=0,0,[KPI Score]/100*[KPI Weighting]) |
| Total Calculated Score | TextBox | =Sum(IIf([KPI Weighting]=0,0,[KPI Score]/100*[KPI Weighting])) |

## Event Procedures

- DeleteRec_Click
- Form_BeforeInsert
