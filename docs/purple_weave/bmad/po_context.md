# purple_weave - Business Logic Overview

## User Interfaces

### Forms

### Action List

**Purpose:** Action List
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- StrCriteria1
- Filter1
- NumberActions
- ActionList
- CriteriaCombo1

**Actions:**
- Calibri
- ClearFilters
- AddGeneralAction
- CloseForm

### Add and Edit Purple Ops Meeting Action

**Purpose:** Add and Edit Purple Weave Action
**Data Source:** Purple Meeting Actions

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Purple Meeting Action ID → Purple Meeting Action ID
- Action → Action
- Principal Project Pillar ID → Principal Project Pillar ID
- Priority → Priority
- Date Created → Date Created
- Department → Department
- Due Date → Due Date
- ... and 2 more

**Actions:**
- Calibri
- CloseForm

### Add and Edit Users

**Purpose:** Add and Edit Users
**Data Source:** DatabaseUsers Purple Ops Meeting

**Input Fields:**
- User ID → User ID
- Username → Username
- Last Modified By → Last Modified By
- Date Modified → Date Modified
- LEVEL → LEVEL
- User Password → User Password
- Department → Department
- RecNum → =GetXofY([Forms]![Frm Add and Edit Users])

**Actions:**
- MS Sans Serif
- CloseForm
- NewRecord

### Change Password

**Purpose:** Password Dialog
**Data Source:** Unbound

**Input Fields:**
- CurrentPassword
- Username
- NewPassword
- ConfirmPassword

**Actions:**
- MS Sans Serif
- CancelButton
- OKButton

### Opening Dialog

**Purpose:** Password Dialog
**Data Source:** Unbound

**Input Fields:**
- Password
- Username
- CurrentUser
- LEVEL

**Actions:**
- MS Sans Serif
- CancelButton

### Principal Project List

**Purpose:** Purple Weave
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- PrincipalProjectList
- StrCriteria1
- Filter1
- NumberPrincipalProjects
- PrincipalProjectStatus
- ActionList
- NumberActive
- ... and 14 more

**Actions:**
- Calibri
- ClearFilters
- ExportLog
- AddPPAction
- AddGeneralAction
- AuditReport
- CloseForm

### Principal Project Pillar High Risk Dialog

**Purpose:** High Risk Dialog
**Data Source:** Principal Project Pillars

**Input Fields:**
- Principal Projet Status ID

**Actions:**
- MS Sans Serif
- OKButton

### Reports

- **Calibri**: Principal Project Allocation Audit (Source: Qry Report Principal Project Allocation Audit)
- **Calibri**: Principal Project Allocation Audit Replaced Companies (Source: Qry SubRpt Principal Project Allocation Audit Replaced Companies)
- **Calibri**: SubRpt Principal Project Pillars (Source: Principal Project Pillars)
