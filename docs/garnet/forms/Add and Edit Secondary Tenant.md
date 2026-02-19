# Form: Add and Edit Secondary Tenant

**Caption:** Add and Edit Secondary Tenants  
**Record Source:** SecondaryTenants  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\garnet\Forms\Frm Add and Edit Secondary Tenant.txt`

## Controls (11)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| MS Sans Serif | CommandButton | - |
| MS Sans Serif | ToggleButton | - |
| Label76 | Label | - |
| Replacement Status Label | Label | - |
| Replacement Status ID | TextBox | Replacement Status ID |
| PrimaryTenant | TextBox | SecondaryTenant |
| DeleteRec | CommandButton | - |
| CloseForm | CommandButton | - |
| RecNum | TextBox | =GetXofY([Forms]![Frm Add and Edit Secondary Tenant]) |
| Label24 | Label | - |
| NewRecord | CommandButton | - |

## Event Procedures

- CloseFOrm_Click
- DeleteRec_Click
- NewRecord_Click
