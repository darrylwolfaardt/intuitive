# Form: Lump Sum Allocation

**Caption:** Lump Sum Allocation  
**Record Source:** Unbound  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\garnet\Forms\Frm Lump Sum Allocation.txt`

## Controls (33)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Tahoma | Label | - |
| Tahoma | CommandButton | - |
| Tahoma | TextBox | - |
| Tahoma | ListBox | - |
| Tahoma | ComboBox | - |
| CompanyList | ListBox | - |
| Label73 | Label | - |
| NumberCompanies | TextBox | - |
| Label91 | Label | - |
| DoTheAllocation | CommandButton | - |
| DeleteRecs | CommandButton | - |
| Principal Project ID | ComboBox | - |
| Programme Year | ComboBox | - |
| Programme Year Label | Label | - |
| Contract Start Date | TextBox | - |
| Contract Start Date Label | Label | - |
| Product ID | ComboBox | - |
| Product ID Label | Label | - |
| Total Programme Amount | TextBox | - |
| Total Programme Amount Label | Label | - |
| Committment Fee | TextBox | - |
| Committment Fee Label | Label | - |
| Monthly or Annually | ComboBox | - |
| Monthly or Annually Label | Label | - |
| Strategic or Nonstrategic | ComboBox | - |
| Strategic or Nonstrategic Label | Label | - |
| Ignition Date | TextBox | - |
| Ignition Date Label | Label | - |
| Principal Project | TextBox | =[Principal Project ID].[Column](1) |
| Label77 | Label | - |
| Principal Project Pillar ID | ComboBox | - |
| Label79 | Label | - |
| CloseForm | CommandButton | - |

## Event Procedures

- DeleteRecs_Click
- CloseFOrm_Click
- DoTheAllocation_Click
- Form_Close
- Form_Open
