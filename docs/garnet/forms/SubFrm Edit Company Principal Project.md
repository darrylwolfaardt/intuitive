# Form: SubFrm Edit Company Principal Project

**Caption:** Edit Company Principal Project  
**Record Source:** Entrepreneur Company Principal Projects  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\garnet\Forms\SubFrm Edit Company Principal Project.txt`

## Controls (46)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Calibri | Label | - |
| Calibri | CommandButton | - |
| Calibri | TextBox | - |
| Calibri | ListBox | - |
| Calibri | ComboBox | - |
| Calibri | ToggleButton | - |
| Entrepreneur Company Principal Project ID | TextBox | Entrepreneur Company Principal Project ID |
| Principal Project Pillar ID | ComboBox | Principal Project Pillar ID |
| Principal Project Pillar ID Label | Label | - |
| Allocated Amount | TextBox | Allocated Amount |
| Allocated Amount Label | Label | - |
| Replacement Status | ComboBox | Replacement Status |
| Replacement Status Label | Label | - |
| Contract Printed | CheckBox | Contract Printed |
| Contract Printed Label | Label | - |
| Entrepreneur Company Programme Years ID | TextBox | Entrepreneur Company Programme Years ID |
| Monthly Allocated Amount | TextBox | Monthly Allocated Amount |
| Label127 | Label | - |
| Lump Sum Allocation | CheckBox | Lump Sum Allocation |
| Label131 | Label | - |
| Replacement For | TextBox | Replacement For |
| Selection Fee Type | ComboBox | Selection Fee Type |
| Selection Fee Type Label | Label | - |
| Selection Fee | TextBox | Selection Fee |
| Selection Fee Label | Label | - |
| DeletePrincipalProject | CommandButton | - |
| SubFrm Total Billed To Date by Company PP | Subform | - |
| Date Contract Signed | TextBox | Date Contract Signed |
| Date Contract Signed Label | Label | - |
| VA Packs Delivered | TextBox | VA Packs Delivered |
| VA Packs Delivered Label | Label | - |
| Line144 | Line | - |
| SA SDM Notified | CheckBox | SA SDM Notified |
| SA SDM Notified Label | Label | - |
| Modified By | TextBox | Modified By |
| Label138 | Label | - |
| Date Modified | TextBox | Date Modified |
| Label140 | Label | - |
| Date Allocation Created | TextBox | Date Allocation Created |
| Label129 | Label | - |
| PrevRecord | CommandButton | - |
| NextRecord | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Company Programme Year]![SubFrm Edit Company  |
| Label24 | Label | - |
| TotalAllocatedAmt | TextBox | =Sum([Allocated Amount]) |
| TotalSelection | TextBox | =Sum([Selection Fee]) |

## Subforms

- SubFrm

## Event Procedures

- Allocated_Amount_AfterUpdate
- DeletePrincipalProject_Click
- Form_Current
- Lump_Sum_Allocation_AfterUpdate
- Monthly_Allocated_Amount_AfterUpdate
- NextRecord_Click
- PrevRecord_Click
- Replacement_Status_AfterUpdate
- Replacement_Status_BeforeUpdate
- Selection_Fee_AfterUpdate
- Selection_Fee_Type_AfterUpdate
