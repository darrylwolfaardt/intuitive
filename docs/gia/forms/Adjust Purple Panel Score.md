# Form: Adjust Purple Panel Score

**Caption:** Adjust Purple Panel Score  
**Record Source:** Unbound  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\gia\Forms\Frm Adjust Purple Panel Score.txt`

## Controls (18)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Current Average Score | TextBox | - |
| Current Average Score Label | Label | - |
| Total Score Percentage | TextBox | =IIf([Possible Score]=0,0,[Current Average Score]/[Possible Score]) |
| Total Score Percentage Label | Label | - |
| Possible Score | TextBox | - |
| Possible Score Label | Label | - |
| Revised Average Score | TextBox | - |
| Revised Average Score Label | Label | - |
| Revised Total Score Percentage | TextBox | =IIf([Possible Score]=0,0,[Revised Average Score]/[Possible Score]) |
| Revised Total Score Percentage Label | Label | - |
| DecreaseBy5 | CommandButton | - |
| IncreaseBy5 | CommandButton | - |
| Reason for Score Adjustment | TextBox | - |
| Reason for Score Adjustment Label | Label | - |
| CloseForm | CommandButton | - |
| SaveAndExit | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DecreaseBy5_Click
- IncreaseBy5_Click
- SaveAndExit_Click
