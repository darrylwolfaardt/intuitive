# Form: SubFrm Sales Brief Finance Distribution Model Type Fees

**Caption:** Sales Brief Finance Distribution Model Type Fees  
**Record Source:** Sales Brief Finance Distribution Model Type Fees  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\emerald\Forms\SubFrm Sales Brief Finance Distribution Model Type Fees.txt`

## Controls (19)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Set-up Fee Label | Label | - |
| Distribution Model Type Label | Label | - |
| Management Fee Label | Label | - |
| Operational Expenses Label | Label | - |
| Label29 | Label | - |
| Label30 | Label | - |
| Sales Brief Finance Distribution Model Type Fee ID | TextBox | Sales Brief Finance Distribution Model Type Fee ID |
| Distribution Model Type ID | ComboBox | Distribution Model Type ID |
| Sales Brief ID | TextBox | Sales Brief ID |
| DeleteRec | CommandButton | - |
| Set-up Fee | TextBox | Set-up Fee |
| Management Fee | TextBox | Management Fee |
| Operational Expenses | TextBox | Operational Expenses |
| TotalDistModelFee | TextBox | =IIf(IsNull([Set-up Fee]),0,[Set-up Fee])+IIf(IsNull([Management Fee]),0,[Manage |
| Combo31 | TextBox | =[Distribution Model Type ID].[Column](2) |
| Text32 | TextBox | =[Distribution Model Type ID].[Column](3) |
| GrandTotalDistModelFee | TextBox | =Sum(IIf(IsNull([Set-up Fee]),0,[Set-up Fee])+IIf(IsNull([Management Fee]),0,[Ma |

## Event Procedures

- DeleteRec_Click
- Distribution_Model_Type_ID_AfterUpdate
- Management_Fee_AfterUpdate
- Operational_Expenses_AfterUpdate
- Set_up_Fee_AfterUpdate
