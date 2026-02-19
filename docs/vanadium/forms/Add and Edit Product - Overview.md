# Form: Add and Edit Product - Overview

**Caption:** Add and Edit Product - Overview  
**Record Source:** Products  
**Has Code Behind:** Yes  
**Source:** `ms_access_files\vanadium\Forms\Frm Add and Edit Product - Overview.txt`

## Controls (44)

| Control Name | Type | Control Source |
|-------------|------|----------------|
| Calibri | Label | - |
| Calibri | CommandButton | - |
| Calibri | TextBox | - |
| Calibri | ListBox | - |
| Calibri | ComboBox | - |
| Calibri | ToggleButton | - |
| Label76 | Label | - |
| Product | TextBox | Product |
| Product Label | Label | - |
| Product ID | TextBox | Product ID |
| Product Description | TextBox | Product Description |
| Product Description Label | Label | - |
| Purpose | TextBox | Purpose |
| Purpose Label | Label | - |
| Client Pain | TextBox | Client Pain |
| Client Pain Label | Label | - |
| User Pain | TextBox | User Pain |
| User Pain Label | Label | - |
| Phase 1 Duration Months | TextBox | Phase 1 Duration Months |
| Phase 1 Duration Months Label | Label | - |
| Phase 1 Duration Years | TextBox | Phase 1 Duration Years |
| Phase 1 Duration Years Label | Label | - |
| Phase 2 Duration Months | TextBox | Phase 2 Duration Months |
| Phase 2 Duration Months Label | Label | - |
| Phase 2 Duration Years | TextBox | Phase 2 Duration Years |
| Phase 2 Duration Years Label | Label | - |
| Phase 3 Duration Months | TextBox | Phase 3 Duration Months |
| Phase 3 Duration Months Label | Label | - |
| Phase 3 Duration Years | TextBox | Phase 3 Duration Years |
| Phase 3 Duration Years Label | Label | - |
| Version Number | TextBox | Version Number |
| Version Number Label | Label | - |
| Date Created | TextBox | Date Created |
| Date Created Label | Label | - |
| ProductStatus | TextBox | =[Product Status ID].[Column](1) |
| ProductStatus Label | Label | - |
| EditViewStatus | CommandButton | - |
| Product Status ID | ComboBox | Product Status ID |
| Product Number | TextBox | Reference Number |
| Reference Number | TextBox | Reference Number |
| Reference Number Label | Label | - |
| Product State | TextBox | Product State |
| Product State Label | Label | - |
| CloseForm | CommandButton | - |

## Event Procedures

- Client_Pain_AfterUpdate
- CloseFOrm_Click
- Document_Version_AfterUpdate
- EditViewStatus_Click
- Form_Deactivate
- Form_Open
- Product_AfterUpdate
- Product_Description_AfterUpdate
- Purpose_AfterUpdate
- User_Pain_AfterUpdate
