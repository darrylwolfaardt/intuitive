# ruby - Business Logic Overview

## User Interfaces

### Forms

### Dialog

**Purpose:** Dialog
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri

**Actions:**
- Calibri
- cmdSave
- cmdSaveClose

### Dialog1

**Purpose:** Dialog
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri

**Actions:**
- Calibri
- cmdSave
- cmdSaveClose

### Add and Edit Admin Item

**Purpose:** Add and Edit Admin Item
**Data Source:** Admin Item LkUp

**Input Fields:**
- Admin Item ID → Admin Item ID
- Admin Item → Admin Item
- Admin Item Duration → Admin Item Duration
- RecNum → =GetXofY([Forms]![Frm Add and Edit Admin Item])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Applicant

**Purpose:** Add and Edit Applicant
**Data Source:** People

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Birth Date → Birth Date
- People ID → People ID
- Phys Line 1 → Phys Line 1
- Phys Line 2 → Phys Line 2
- Phys Line 3 → Phys Line 3
- Phys Postal Code → Phys Postal Code
- First Name → First Name
- ... and 63 more

**Actions:**
- Calibri
- CopyStreetAddress
- BrowseForFile
- OpenFile
- CloseForm
- ExitNoSave

### Add and Edit Application Onboarding Information

**Purpose:** Add and Edit Application Onboarding Information
**Data Source:** People

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People ID → People ID
- Office Location → Office Location
- Email → Email
- Text343 → =[Forms]![Frm Add and Edit Applicant]![First Name] & \

**Actions:**
- Calibri
- DistributeOnboardingForm
- CloseForm
- ExitNoSave

### Add and Edit Application Stages

**Purpose:** Add and Edit Process Step
**Data Source:** Application Stages

**Input Fields:**
- Application Stage → Application Stage
- Stage Number → Stage Number
- RecNum → =GetXofY(Forms![Frm Add and Edit Application Stages])

**Actions:**
- MS Sans Serif
- CloseForm
- NewRecord

### Add and Edit Application Status

**Purpose:** Add and Edit Application Status
**Data Source:** Application Status

**Input Fields:**
- Application Status ID → Application Status ID
- Application Status → Application Status
- Sort Order → Sort Order
- Active → Active
- Report Point → Report Point
- Time Unit → Time Unit
- Default Step → Default Step
- Assessment Step → Assessment Step
- Stage Number → Stage Number
- RecNum → =GetXofY([Forms]![Frm Add and Edit Application Status])

**Actions:**
- MS Sans Serif
- CloseForm
- NewRecord

### Add and Edit Assessment Types

**Purpose:** Add and Edit Assessment Types
**Data Source:** Assessment Types

**Input Fields:**
- Assessment Type ID → Assessment Type ID
- Assessment Type → Assessment Type
- RecNum → =GetXofY([Forms]![Frm Add and Edit Assessment Types])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Company

**Purpose:** Add and Edit Applicant
**Data Source:** Companies

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Company ID → Company ID
- Physical Address 1 → Physical Address 1
- Physical Address 2 → Physical Address 2
- Physical Suburb → Physical Suburb
- Physical Postal Code → Physical Postal Code
- Company Name → Company Name
- Company Trading Name → Company Trading Name
- ... and 21 more

**Actions:**
- Calibri
- CopyStreetAddress
- CloseForm

### Add and Edit Country

**Purpose:** Add and Edit Country
**Data Source:** CountryLookup

**Input Fields:**
- Country ID → Country ID
- Country → Country
- Country Code → Country Code
- Active → Active
- RecNum → =GetXofY([Forms]![Frm Add and Edit Country])

**Actions:**
- MS Sans Serif
- CloseForm
- NewRecord

### Add and Edit CV Not Suitable Reason

**Purpose:** Add and Edit CV Not Suitable Reason
**Data Source:** CV Not Suitable Reasons

**Input Fields:**
- CV Not Suitable Reason ID → CV Not Suitable Reason ID
- CV Not Suitable Reason → CV Not Suitable Reason
- Sort Order → Sort Order
- Active → Active
- RecNum → =GetXofY([Forms]![Frm Add and Edit CV Not Suitable Reason])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Employee

**Purpose:** Add and Edit Employee
**Data Source:** People

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Birth Date → Birth Date
- People ID → People ID
- Phys Line 1 → Phys Line 1
- Phys Line 2 → Phys Line 2
- Phys Line 3 → Phys Line 3
- Phys Postal Code → Phys Postal Code
- First Name → First Name
- ... and 63 more

**Actions:**
- Calibri
- CopyStreetAddress
- BrowseForFile
- OpenFile
- CloseForm
- ExitNoSave

### Add and Edit Employment Equity Job Category

**Purpose:** Add and Edit Employment Equity Job Category
**Data Source:** Employment Equity Job Categories

**Input Fields:**
- EE Job Category ID → EE Job Category ID
- Employment Equity Job Category → Employment Equity Job Category
- RecNum → =GetXofY([Forms]![Frm Add and Edit Employment Equity Job Category])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Grievance Process Outcome

**Purpose:** Add and Edit Grievance Process Outcome
**Data Source:** Grievance Process Outcome LkUp

**Input Fields:**
- Grievance Process Outcome ID → Grievance Process Outcome ID
- Grievance Process Outcome → Grievance Process Outcome
- RecNum → =GetXofY([Forms]![Frm Add and Edit Grievance Process Outcome])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Hearing Process Outcome

**Purpose:** Add and Edit Hearing Process Outcome
**Data Source:** Hearing Process Outcome LkUp

**Input Fields:**
- Hearing Process Outcome ID → Hearing Process Outcome ID
- Hearing Process Outcome → Hearing Process Outcome
- RecNum → =GetXofY([Forms]![Frm Add and Edit Hearing Process Outcome])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit How Heard Options

**Purpose:** Add and Edit How Heard Options
**Data Source:** HowHeardLkUp

**Input Fields:**
- How Heard ID → How Heard ID
- How Heard → How Heard
- RecNum → =GetXofY([Forms]![Frm Add and Edit How Heard Options])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Investigation Process Result

**Purpose:** Add and Edit Investigation Process Result
**Data Source:** Investigation Process Result LkUp

**Input Fields:**
- Investigation Process Result ID → Investigation Process Result ID
- Investigation Process Result → Investigation Process Result
- RecNum → =GetXofY([Forms]![Frm Add and Edit Investigation Process Result])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Job Code

**Purpose:** Add and Edit Job Code
**Data Source:** Job Codes

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Job → Job
- Job ID → Job ID
- Active → Active
- Job Code → Job Code
- DESCRIPTION → DESCRIPTION
- Management → Management
- EE Job Category ID → EE Job Category ID
- ... and 2 more

**Actions:**
- Calibri
- BrowseForFile
- OpenFile
- CloseForm

### Add and Edit On Boarding Recipients

**Purpose:** Add and Edit CV Not Suitable Reason
**Data Source:** On Boarding Form Recipients

**Input Fields:**
- On Boarding Recipient ID → On Boarding Recipient ID
- On Boarding Recipient Email → On Boarding Recipient Email
- RecNum → =GetXofY([Forms]![Frm Add and Edit On Boarding Recipients])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Onboarding Information

**Purpose:** Add and Edit Onboarding Information
**Data Source:** People

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People ID → People ID
- Office Location → Office Location
- Email → Email
- Text343 → =[Forms]![Frm Add and Edit Employee]![First Name] & \

**Actions:**
- Calibri
- DistributeOnboardingForm
- CloseForm
- ExitNoSave

### Add and Edit Organisational Code

**Purpose:** Add and Edit Organisational Code
**Data Source:** Organisational Codes

**Input Fields:**
- Organisational ID → Organisational ID
- Organisational Unit → Organisational Unit
- Active → Active
- Organisational Code → Organisational Code
- Key Item → Key Item
- Organisational Unit Description → Organisational Unit Description
- Organisational Unit Parent → Organisational Unit Parent
- RecNum → =GetXofY([Forms]![Frm Add and Edit Organisational Code])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Pay Point

**Purpose:** Add and Edit Pay Point
**Data Source:** Pay Points

**Input Fields:**
- Pay Point ID → Pay Point ID
- Pay Point → Pay Point
- Active → Active
- RecNum → =GetXofY([Forms]![Frm Add and Edit Pay Point])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Payroll Item

**Purpose:** Add and Edit Payroll Item
**Data Source:** Payroll Item LkUp

**Input Fields:**
- Payroll Item ID → Payroll Item ID
- Payroll Item → Payroll Item
- RecNum → =GetXofY([Forms]![Frm Add and Edit Payroll Item])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit People Admin Information

**Purpose:** Add and Edit Admin Information
**Data Source:** People Enrichment Training

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People Admin Information ID
- Date Captured
- People ID
- Notes
- Duration
- Admin Item
- Captured By

**Actions:**
- Calibri
- CloseForm
- SaveAndExit

### Add and Edit People Awards Recognition

**Purpose:** Add and Edit People Awards Recognition
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People Awards ID
- Date Captured
- People ID
- Quarter
- Quarter Year
- Award Name
- Forum
- ... and 2 more

**Actions:**
- Calibri
- CloseForm
- SaveAndExit

### Add and Edit People Badges

**Purpose:** Add and Edit People Badges
**Data Source:** Badge

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People Qualification ID
- Date Assigned
- People ID
- Badge
- Badge ID

**Actions:**
- Calibri
- CloseForm
- SaveAndExit

### Add and Edit People Care Record

**Purpose:** Add and Edit People Care Record
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People Care Record ID
- Date Captured
- People ID
- Quarter
- Quarter Year
- Care Received
- Number Sessions
- ... and 2 more

**Actions:**
- Calibri
- CloseForm
- SaveAndExit

### Add and Edit People Disciplinary Grievance Process

**Purpose:** Add and Edit Grievance Process
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People Disciplinary Grievance Process ID
- Date Captured
- People ID
- Captured By
- Reason Provided
- Lodged Against
- Record of Steps Taken
- ... and 2 more

**Actions:**
- Calibri
- CloseForm
- SaveAndExit

### Add and Edit People Disciplinary Hearing Process

**Purpose:** Add and Edit Hearing Process
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People Disciplinary Hearing Process ID
- Date Captured
- People ID
- Hearing Date
- Captured By
- Charges
- Chairperson
- ... and 2 more

**Actions:**
- Calibri
- CloseForm
- SaveAndExit

### Add and Edit People Disciplinary Investigation Process

**Purpose:** Add and Edit Enrichment Training
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People Disciplinary Investigation Process ID
- Date Started
- People ID
- Date Closed
- Started By
- Reason
- Notes
- ... and 1 more

**Actions:**
- Calibri
- CloseForm
- SaveAndExit

### Add and Edit People Disciplinary Warning Letter

**Purpose:** Add and Edit Warning Letter
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People Disciplinary Warning Letter ID
- Date Issued
- People ID
- Expiry Date
- Issued By
- Reason
- Validity
- ... and 1 more

**Actions:**
- Calibri
- CloseForm
- SaveAndExit

### Add and Edit People Enrichment Training

**Purpose:** Add and Edit Enrichment Training
**Data Source:** People Enrichment Training

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People Enrichment Training ID
- NQF Level
- Start Date
- People ID
- Training Cost
- Course Name
- Facilitator

**Actions:**
- Calibri
- CloseForm
- SaveAndExit

### Add and Edit People MeGRAPH Scores

**Purpose:** Add and Edit MeGrah Scores
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People MeGRAPH ID
- Date Captured
- People ID
- Quarter
- Quarter Year
- Me Score
- G Score
- ... and 4 more

**Actions:**
- Calibri
- CloseForm
- SaveAndExit

### Add and Edit People Payroll Information

**Purpose:** Add and Edit Payroll Information
**Data Source:** People Enrichment Training

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People Payroll Information ID
- Date Captured
- People ID
- Notes
- Payroll Period Year
- Payroll Item
- Payroll Period Month

**Actions:**
- Calibri
- CloseForm
- SaveAndExit

### Add and Edit People Poor Performance Checkin Meeting

**Purpose:** Add and Edit Poor Performance Meeting A
**Data Source:** People Enrichment Training

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Applicant → =[Forms]![Frm Add and Edit Employee]![First Name] & \
- People Poor Performance Checkin ID
- Checkin Date
- People ID
- Progress Since Last Session
- Raizcorpuscle Performance
- Aspects of Poor Performance
- ... and 3 more

**Actions:**
- Calibri
- CloseForm
- SaveAndExit

### Add and Edit People Poor Performance Meeting A

**Purpose:** Add and Edit Poor Performance Meeting A
**Data Source:** People Enrichment Training

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People Poor Work Performance ID
- Meeting A Date
- People ID
- Proposed Meeting B Date
- Aspects of Poor Performance
- Standards of Work Performance
- Coaching Assistance Provided
- ... and 1 more

**Actions:**
- Calibri
- CloseForm
- SaveAndExit

### Add and Edit People Poor Performance Meeting B

**Purpose:** Add and Edit Poor Performance Meeting B
**Data Source:** People Enrichment Training

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People Poor Work Performance ID
- Proposed Meeting C Date 1
- People ID
- Meeting B Date
- Aspects of Poor Performance
- Meeting B Employees Comments
- Meeting B Changes to Job Specification
- ... and 4 more

**Actions:**
- Calibri
- CloseForm
- SaveAndExit

### Add and Edit People Poor Performance Meeting C

**Purpose:** Add and Edit Poor Performance Meeting C
**Data Source:** People Enrichment Training

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People Poor Work Performance ID
- Meeting C Date
- People ID
- Aspects of Poor Performance
- Meeting A Date
- Meeting B Changes to Job Specification
- Meeting C Employees Comments
- ... and 5 more

**Actions:**
- Calibri
- CloseForm
- SaveAndExit

### Add and Edit People Qualifications and Certifications

**Purpose:** Add and Edit Qualifications and Certifications
**Data Source:** People Enrichment Training

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People Qualification ID
- Date Obtained
- People ID
- Qualification Cost
- Qualification
- Institution
- Expiry Date

**Actions:**
- Calibri
- CloseForm
- SaveAndExit

### Add and Edit People Training Module Status

**Purpose:** Add and Edit People Training Module Status
**Data Source:** People Training Module Status

**Input Fields:**
- People Training Module Status ID → People Training Module Status ID
- People Training Module Status → People Training Module Status
- RecNum → =GetXofY([Forms]![Frm Add and Edit People Training Module Status])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit People Training Modules and Sessions

**Purpose:** Add and Edit Training Modules
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- TheID
- Course Name
- Training Version → =[Job Code Training Module ID].[Column](5)
- Quiz Score
- Assessment Score
- Date Scheduled
- Job Code Training Module ID
- ... and 8 more

**Actions:**
- Calibri
- CloseForm
- SaveAndExit
- SaveAndAdd

### Add and Edit Position Status

**Purpose:** Add and Edit Position Status
**Data Source:** Position Status

**Input Fields:**
- Position Status ID → Position Status ID
- Position Status → Position Status
- Sort Order → Sort Order
- Active → Active
- RecNum → =GetXofY([Forms]![Frm Add and Edit Position Status])

**Actions:**
- MS Sans Serif
- CloseForm
- NewRecord

### Add and Edit Position

**Purpose:** Add and Edit Position
**Data Source:** Positions

**Input Fields:**
- Calibri
- Calibri
- Calibri
- The Employee
- Position Effective Date → Position Effective Date
- Training Approver ID → Training Approver ID
- Position Status ID → Position Status ID
- Second Training Approver ID → Second Training Approver ID
- Organisational ID → Organisational ID
- Job ID → Job ID
- ... and 13 more

**Actions:**
- Calibri
- CloseForm

### Add and Edit Pre Appointment Document Category

**Purpose:** Add and Edit Pre Appointment Document Category
**Data Source:** Pre Appointment Document Categories

**Input Fields:**
- Pre Appointment Document Category ID → Pre Appointment Document Category ID
- Pre Appointment Document Category → Pre Appointment Document Category
- Sort Order → Sort Order
- RecNum → =GetXofY([Forms]![Frm Add and Edit Pre Appointment Document Category])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Pre Appointment Documents

**Purpose:** Pre Appointment Document List
**Data Source:** Pre Appointment Document Categories

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- DocumentCategoryList
- Pre Appointment Document Category ID → Pre Appointment Document Category ID

**Actions:**
- Tahoma
- CloseForm

### Add and Edit Race

**Purpose:** Add and Edit Race
**Data Source:** RaceLkUp Ruby

**Input Fields:**
- Race ID → Race ID
- Race → Race
- RecNum → =GetXofY([Forms]![Frm Add and Edit Race])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Regret Reason

**Purpose:** Add and Edit Regret Reason
**Data Source:** Regret Reasons

**Input Fields:**
- Regret Reason ID → Regret Reason ID
- Regret Reason → Regret Reason
- Sort Order → Sort Order
- Active → Active
- Always Include → Always Include
- RecNum → =GetXofY(Forms![Frm Add and Edit Regret Reason])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Telephone Interview Question Category

**Purpose:** Add and Edit Telephone Interview Question Category
**Data Source:** Telephone Interview Question Categories

**Input Fields:**
- TI Question Category ID → TI Question Category ID
- Telephone Interview Question Category → Telephone Interview Question Category
- Sort Order → Sort Order
- RecNum → =GetXofY([Forms]![Frm Add and Edit Telephone Interview Question Category])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Telephone Interview Questions

**Purpose:** Question Bank List
**Data Source:** Telephone Interview Question Categories

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- QuestionCategoryList
- TI Question Category ID → TI Question Category ID

**Actions:**
- Tahoma
- CloseForm

### Add and Edit Three Plus One Review Meeting

**Purpose:** Frm Add and Edit Three Plus One Review Meeting
**Data Source:** People Three Plus One

**Input Fields:**
- Calibri
- Applicant → =Forms![Frm Add and Edit Applicant]![First Name] & \
- Interviewed By → Interviewed By
- Date of Review → Date of Review
- People ID → People ID
- Perfromance Evaluation Score Reasons → Perfromance Evaluation Score Reasons

**Actions:**
- Calibri
- CloseForm
- PrintInterview

### Add and Edit Training Courses

**Purpose:** Add and Edit Training Course
**Data Source:** Training Courses

**Input Fields:**
- Training Course ID → Training Course ID
- Course → Course
- RecNum → =GetXofY([Forms]![Frm Add and Edit Training Courses])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add and Edit Training Modules and Sessions

**Purpose:** Add and Edit Training Modules and Sessions
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Module Name
- TheID
- Module Duration
- Module Descriptor
- Module Objectives
- Training Version
- Assessment Version
- ... and 6 more

**Actions:**
- Calibri
- CloseForm
- SaveAndExit
- SaveAndAdd

### Add and Edit Training Modules

**Purpose:** Add and Edit Training Modules and Sessions
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Module Name
- TheID
- Module Duration
- Module Descriptor
- Module Objectives
- Training Version
- Assessment Version
- ... and 5 more

**Actions:**
- Calibri
- CloseForm
- SaveAndExit
- SaveAndAdd

### Add and Edit Users

**Purpose:** Add and Edit Users
**Data Source:** DatabaseUsersRuby

**Input Fields:**
- User ID → User ID
- Username → Username
- Last Modified By → Last Modified By
- Date Modified → Date Modified
- LEVEL → LEVEL
- User Password → User Password
- First Name → First Name
- Surname → Surname
- Email → Email
- RecNum → =GetXofY([Forms]![Frm Add and Edit Users])

**Actions:**
- MS Sans Serif
- CloseForm
- NewRecord

### Add and Edit Warning Letter Level

**Purpose:** Add and Edit Warning Letter Level
**Data Source:** Warning Letter Level LkUp

**Input Fields:**
- Warning Letter Level ID → Warning Letter Level ID
- Warning Letter Level → Warning Letter Level
- RecNum → =GetXofY([Forms]![Frm Add and Edit Warning Letter Level])

**Actions:**
- MS Sans Serif
- DeleteRec
- CloseForm
- NewRecord

### Add Application

**Purpose:** Add and Edit Position
**Data Source:** Applications

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Application Date → Application Date
- People ID → People ID
- Position ID → Position ID
- How Heard About Position → How Heard About Position
- Application ID → Application ID
- Considerations → Application Notes
- Application Status ID → Application Status ID
- ... and 3 more

**Actions:**
- Calibri
- EditApplicant
- CloseForm

### Add Badges

**Purpose:** Add Badges
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Badge
- TheID

**Actions:**
- Calibri
- CloseForm
- SaveAndExit
- SaveAndAdd

### Add People Badges

**Purpose:** Add People Badges
**Data Source:** Badge

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People Qualification ID
- Date Assigned
- People ID
- Badge ID

**Actions:**
- Calibri
- CloseForm
- SaveAndExit

### Bagdes List

**Purpose:** Badges List
**Data Source:** Unbound

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- ModuleList
- StrCriteria1

**Actions:**
- Tahoma
- AddBadge
- ClearFilter
- CloseForm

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

### Check Duplicates

**Purpose:** Check Duplicates
**Data Source:** Unbound

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- ApplicantList
- NumberApplicants
- StrCriteria1

**Actions:**
- Tahoma
- CloseForm

### Choose People List

**Purpose:** Choose People List
**Data Source:** Unbound

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- PeopleList
- StrCriteria1
- JobList
- ApplicationList

**Actions:**
- Tahoma
- AddPerson
- AddSelectedPerson
- CloseForm

### Company List

**Purpose:** Company List
**Data Source:** Unbound

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- CompanyList
- NumberEmployees

**Actions:**
- Tahoma
- AddCompany
- CloseForm

### Configure Job Application Steps

**Purpose:** Configure Job Application Steps
**Data Source:** Unbound

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- Label76 → =\
- NotInTheList
- JobID
- InTheList

**Actions:**
- Tahoma
- AddToList
- CloseForm

### Configure Job Regret Reasons

**Purpose:** Configure Job Regret Reasons
**Data Source:** Unbound

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- Label76 → =\
- NotInTheList
- JobID
- InTheList

**Actions:**
- Tahoma
- AddToList
- CloseForm

### Copy Applications Dialog

**Purpose:** People List
**Data Source:** Unbound

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- PositionList
- ApplicationList

**Actions:**
- Tahoma
- DoTheCopy
- CloseForm

### Create Open From Terminated

**Purpose:** Create Open From Terminated
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- Text124 → =\

**Actions:**
- Calibri
- OKButton
- CancelButton

### Edit Application Status

**Purpose:** Edit Submission
**Data Source:** Unbound

**Input Fields:**
- TopLabel
- Application Notes
- How Heard About Position
- ApplicationList
- Application ID
- Application Status Notes
- Application Status ID
- Regret Reason ID
- People ID
- Position ID
- ... and 3 more

**Actions:**
- MS Sans Serif
- EditApplicant
- CloseForm
- SaveIt

### Edit Badges

**Purpose:** Edit Badges
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- TheID
- Badge

**Actions:**
- Calibri
- CloseForm
- SaveAndExit
- SaveAndAdd

### Edit Job Code Pre Appointment Documents

**Purpose:** Edit Job Code Pre Appointment Documents
**Data Source:** Pre Appointment Document Categories

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- Label76 → =\
- DocumentCategoryList
- Pre Appointment Document Category ID → Pre Appointment Document Category ID

**Actions:**
- Tahoma
- CloseForm

### Edit Job Code Telephone Interview Questions

**Purpose:** Edit Job Code Telephone Interview Questions
**Data Source:** Telephone Interview Question Categories

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- Label76 → =\
- QuestionCategoryList
- TI Question Category ID → TI Question Category ID

**Actions:**
- Tahoma
- CloseForm

### Edit Job Code Training Modules

**Purpose:** Edit Job Code Telephone Interview Questions
**Data Source:** Telephone Interview Question Categories

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- Label76 → =\

**Actions:**
- Tahoma
- CloseForm

### Edit Job Code Training Sessions

**Purpose:** Edit Job Code Telephone Interview Questions
**Data Source:** Telephone Interview Question Categories

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- Label76 → =\

**Actions:**
- Tahoma
- CloseForm

### Edit Onboarding Applicant

**Purpose:** Edit Onboarding Applicant
**Data Source:** Unbound

**Input Fields:**
- TopLabel
- Application Notes
- Application ID
- Application Status Notes
- Application Status ID
- People ID
- Position ID
- Start Date
- Job ID

**Actions:**
- MS Sans Serif
- EditApplicant
- CloseForm
- SaveIt

### Edit Probation Interview Question Responses

**Purpose:** Edit Probation Interview Question Responses
**Data Source:** People Probabtion Interviews

**Input Fields:**
- Calibri
- Calibri
- Applicant → =[Forms]![Frm Add and Edit Employee]![First Name] & \
- Interviewed By → Interviewed By
- Date Interviewed → Date Interviewed
- People ID → People ID
- Interview Type ID → Interview Type ID
- Perfromance Evaluation Score Reasons → Perfromance Evaluation Score Reasons

**Actions:**
- Calibri
- CloseForm
- PrintInterview

### Edit Probation Settling In Responses

**Purpose:** Add and Edit Probabtion Settling In Interview
**Data Source:** People Probabtion Interviews

**Input Fields:**
- Calibri
- Applicant → =[Forms]![Frm Add and Edit Employee]![First Name] & \
- Interviewed By → Interviewed By
- Date Interviewed → Date Interviewed
- People ID → People ID
- Interviewer Comments → Interviewer Comments
- Actions to be Taken → Actions to be Taken

**Actions:**
- Calibri
- CloseForm
- PrintInterview

### Edit Telephone Interview Question Responses

**Purpose:** Frm Edit Telephone Interview Question Responses
**Data Source:** Qry Edit Telephone Interview Question Responses

**Input Fields:**
- Calibri
- Applicant → Applicant
- Job → Job
- Pay Point → Pay Point
- Telephone Interviewer → Telephone Interviewer
- Telephone Interview Date → Telephone Interview Date
- Telephone Interview Question Category → Telephone Interview Question Category
- Telephone Interview Question → Telephone Interview Question
- Telephone Interview Question Detail → Telephone Interview Question Detail
- Telephone Interview Response → Telephone Interview Response

**Actions:**
- Calibri
- CloseForm
- PrintInterview

### Edit Three Plus One Review

**Purpose:** Edit Three Plus One Responses
**Data Source:** People Three Plus One

**Input Fields:**
- Calibri
- Applicant → =[Forms]![Frm Add and Edit Employee]![First Name] & \
- Reviewed By → Reviewed By
- Date of Review → Date of Review
- Measurement Period From → Measurement Period From
- Measurement Period To → Measurement Period To
- People Three Plus One ID → People Three Plus One ID
- People ID → =[Forms]![Frm Add and Edit Employee]![People ID]
- Evidence to Adjust Score → Evidence to Adjust Score
- Total Avg Score → =[Total Avg Score Percentage]/20
- ... and 7 more

**Actions:**
- Calibri
- CloseForm
- PrintInterview
- Email Indidvidual ISP Report

### Filled Position Report Dialog

**Purpose:** Filled Position Report Dialog
**Data Source:** Unbound

**Input Fields:**
- Position ID
- PayPoint → =[Position ID].[Column](2)
- FilledBy → =[Position ID].[Column](3)

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Job Code List

**Purpose:** Job Code List
**Data Source:** Unbound

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- JobCodeList
- StrCriteria1
- JobPeopleList
- JobApplicationStepList
- JobRegretReasonList

**Actions:**
- Tahoma
- AddJob
- ClearFilters
- EditApplicationSteps
- EditRegretReasons
- OpenJobProfile
- ViewTelephoneInterviewQuestions
- ViewPreAppointmentDocuments
- ViewTrainingModules
- CloseForm

### Maintenance Menu

**Purpose:** Maintenance Menu
**Data Source:** Unbound

**Actions:**
- MS Sans Serif
- CloseForm
- ApplicationStatus
- HowHeardOptions
- JobCodes
- OrganisationalCodes
- RegretReasons
- PeopleInformation
- PayPoints
- Companies
- Countries
- Race
- CVNotSuitableReasons
- DatabaseUsers
- EEJobCategories
- TelephoneInterviewQuestionCategories
- TelephoneInterviewQuestions
- AssessmentTypes
- PreAppointmentDocuments
- PreAppointmentDocumentCategories
- OnBoardingRecipients
- TrainingCourses
- TrainingModulesSessions
- InvestigationProcessResults
- WarningLetterLevels
- HearingProcessOutcomes
- GrievanceProcessOutcomes
- AdminItems
- PayrollItems
- PeopleTrainingModuleStatus
- Badges

### Onboarding List

**Purpose:** People Practices - Onboarding
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- StrCriteria1
- CriteriaCombo1
- ApplicantList
- Filter1
- ApplicationStatus
- People ID → =[ApplicantList].[Column](1)

**Actions:**
- Calibri
- ClearFilters
- ReportMenu
- EditEmployee
- MaintenanceFunction
- PeopleInformation
- DuplicateFunction
- PrintPreAppointmentPack
- CloseForm

### Opening Dialog

**Purpose:** Password Dialog
**Data Source:** Unbound

**Input Fields:**
- Password
- Username
- CurrentUser
- LEVEL
- Role
- Delivery Location ID
- Distribution Model ID
- UserDeliveryLocation

**Actions:**
- MS Sans Serif
- CancelButton

### People Admin Information

**Purpose:** People Admin Information
**Data Source:** People

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People ID → People ID
- Text343 → =[Forms]![Frm Add and Edit Employee]![First Name] & \
- AdminInformationList
- People Partner → People Partner

**Actions:**
- Calibri
- AddAdminInformation
- CloseForm

### People Disciplinary Information

**Purpose:** People Disciplinary Information
**Data Source:** People

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People ID → People ID
- Text343 → =[Forms]![Frm Add and Edit Employee]![First Name] & \
- WarningLetterList
- InvestigationProcessList
- HearingProcessList
- GrievanceProcessList

**Actions:**
- Calibri
- AddWarningLetter
- AddInvestigationProcess
- AddHearingProcess
- AddGrievanceProcess
- CloseForm

### People List

**Purpose:** People List
**Data Source:** Unbound

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- PeopleList
- StrCriteria1
- JobList
- ApplicationList

**Actions:**
- Tahoma
- AddPerson
- ViewTelephoneInterview
- CloseForm

### People Payroll Information

**Purpose:** People Payroll Information
**Data Source:** People

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People ID → People ID
- Text343 → =[Forms]![Frm Add and Edit Employee]![First Name] & \
- PayrollInformationList

**Actions:**
- Calibri
- AddPayrollInformation
- CloseForm

### People Performance Information

**Purpose:** People Performance Information
**Data Source:** People

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People ID → People ID
- Text343 → =[Forms]![Frm Add and Edit Employee]![First Name] & \
- ProbationReviewList
- ThreePlusOneReviewList
- MeGRAPHList
- AwardRecognitionList
- CareRecordList
- ... and 1 more

**Actions:**
- Calibri
- AddProbationReview
- AddThreePlusOneReview
- AddMeGRAPHScores
- AddAwardRecognition
- AddCareRecord
- AddPerformanceReviewMeeting
- AddCheckinMeeting
- CloseForm

### People Training Information

**Purpose:** People Training Information
**Data Source:** People

**Input Fields:**
- Calibri
- Calibri
- Calibri
- People ID → People ID
- Text343 → =[Forms]![Frm Add and Edit Employee]![First Name] & \
- Job ID → =[Forms]![Frm People Vault List]![PositionList].[Column](2)
- TrainingModuleList
- EnrichmentTrainingList
- QualificationsCertificationsList
- BadgesList

**Actions:**
- Calibri
- AddTrainingModule
- AddEnrichmentTraining
- AddQualificationCertification
- AddBadge
- PrintSummary
- PrintDevelopmentJourney
- CloseForm

### People Vault List

**Purpose:** People Practices - People Vault
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- StrCriteria1
- CriteriaCombo1
- PositionList
- Filter1
- PositionStatus
- People ID → =[PositionList].[Column](1)

**Actions:**
- Calibri
- ClearFilters
- ReportMenu
- EditPosiiton
- MaintenanceFunction
- ViewOtherApplicants
- PeopleInformation
- DuplicateFunction
- CopyApplications
- CloseForm

### People Vault Review Applications

**Purpose:** Choose People List
**Data Source:** Unbound

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- ApplicationList

**Actions:**
- Tahoma
- CloseForm

### Recruitment List

**Purpose:** People Practices - Recruitment Hub
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Calibri
- Calibri
- StrCriteria1
- CriteriaCombo1
- PositionList
- Filter1
- PositionStatus
- ApplicationList
- JobID

**Actions:**
- Calibri
- AddPosition
- ClearFilters
- ReportMenu
- AddApplicant
- MaintenanceFunction
- PeopleInformation
- DuplicateFunction
- OpenJobProfile
- TelephoneInterview
- CopyApplications
- Command42
- CloseForm

### Remove Duplicates

**Purpose:** Check Duplicates
**Data Source:** Unbound

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma

**Actions:**
- Tahoma
- MergeDuplicates
- CloseForm

### Report Menu

**Purpose:** Report Menu
**Data Source:** Unbound

**Actions:**
- MS Sans Serif
- CloseForm
- ExportEmployeeListToExcel
- ApplicationStatusRatiobyPosition
- RegretCVNotSuitableRatiosbyPosition
- TeamActivityReports
- ExportOpalReports
- HowHeardStatistics
- BlacklistedReport
- LeadsSummaryReport
- ExecutiveLeadsSummaryReport
- NumberApplicationsReport
- ISPSummaryReport
- ISPExceptionReport
- ISPIndividualReport
- ISPPerformanceReporttoExcel
- DevelopmentJourneyReport
- QualificationsReporttoExcel
- WarningsReport
- ProbationReviewReport
- MeGRAPHReporttoExcel
- MeGRAPHExeptionReport
- CareReporttoExcel
- AwardsAndRecognitionReport
- NewStartsReport
- ExitsReport
- TTFReporttoExcel

### Reports Awards and Recognition Dialog

**Purpose:** Reports Awards and Recognition Dialog
**Data Source:** Unbound

**Input Fields:**
- Start Date
- Company ID

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Reports Care Dialog

**Purpose:** Reports Care  Dialog
**Data Source:** Unbound

**Input Fields:**
- Start Date
- Company ID

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Reports Company Dialog

**Purpose:** Reports Company Dialog
**Data Source:** Unbound

**Input Fields:**
- Company ID

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Reports Date Dialog

**Purpose:** Reports Date Dialog
**Data Source:** Unbound

**Input Fields:**
- StartDate

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Reports Development Journey Dialog

**Purpose:** Frm Reports Development Journey Dialog
**Data Source:** Unbound

**Input Fields:**
- Calibri
- People ID

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Reports Exits Dialog

**Purpose:** Reports Exits Dialog
**Data Source:** Unbound

**Input Fields:**
- Start Date
- Company ID

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Reports ISP Exception Dialog

**Purpose:** Reports ISP Exception Dialog
**Data Source:** Unbound

**Input Fields:**
- Company ID
- Measurement Period From
- Measurement Period To

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Reports ISP Individual Dialog

**Purpose:** Frm Reports ISP Individual Dialog
**Data Source:** Unbound

**Input Fields:**
- Calibri
- People ID
- Measurement Period From
- Measurement Period To

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Reports ISP Performance Dialog

**Purpose:** Frm Reports ISP Performance Dialog
**Data Source:** Unbound

**Input Fields:**
- Organisational ID

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Reports ISP Summary Dialog

**Purpose:** Reports ISP Summary Dialog
**Data Source:** Unbound

**Input Fields:**
- Organisational ID
- Pay Point ID
- Measurement Period From
- Measurement Period To

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Reports Measurment Period Dialog

**Purpose:** Reports Measurement Period Dialog
**Data Source:** Unbound

**Input Fields:**
- Measurement Period From
- Measurement Period To

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Reports MeGRAPH Dialog

**Purpose:** Frm Reports Development Journey Dialog
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Organisational ID

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Reports MEGRAPH1 Dialog

**Purpose:** Reports MeGRAPH Dialog
**Data Source:** Unbound

**Input Fields:**
- Organisational ID
- Pay Point ID
- Measurement Period From
- Measurement Period To

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Reports New Starts Dialog

**Purpose:** Reports New Starts Dialog
**Data Source:** Unbound

**Input Fields:**
- Company ID
- Start Date

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Reports Probation Review Dialog

**Purpose:** Frm Reports Probation Review Dialog
**Data Source:** Unbound

**Input Fields:**
- Calibri
- People ID

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Reports Qualifications Dialog

**Purpose:** Frm Reports Qualifications Dialog
**Data Source:** Unbound

**Input Fields:**
- Calibri
- Company ID

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Reports Single Date Dialog

**Purpose:** Reports Date Dialog
**Data Source:** Unbound

**Input Fields:**
- StartDate
- PrevDate → =DateAdd(\

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Reports Time To Fill Dialog

**Purpose:** Reports Company Dialog
**Data Source:** SELECT DISTINCT [Job Codes].[Job ID], [Job Codes].Job FROM [Job Codes]; 

**Input Fields:**
- Job ID
- Start Date
- Position Status ID

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Team Activity Report Dialog

**Purpose:** Team Activity Report Dialog
**Data Source:** Unbound

**Input Fields:**
- StartDate
- ModifiedBy

**Actions:**
- MS Sans Serif
- OKButton
- CancelButton

### Training Module and Session List

**Purpose:** Training Module and Session List
**Data Source:** Unbound

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- ModuleSessionList
- StrCriteria1

**Actions:**
- Tahoma
- AddModuleSession
- ClearFilter
- CloseForm

### Training Module List

**Purpose:** Training Module List
**Data Source:** Unbound

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- ModuleList
- StrCriteria1

**Actions:**
- Tahoma
- AddModule
- ClearFilter
- CloseForm

### View Job Code Pre Appointment Documents

**Purpose:** View Job Code Telephone Interview Questions
**Data Source:** Qry Job Codes and Pre Appointment Document Categories List

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- Label76 → =\
- DocumentCategoryList
- Pre Appointment Document Category ID → Pre Appointment Document Category ID
- Job ID → Job ID

**Actions:**
- Tahoma
- AddPreAppointmentDocuments
- CloseForm

### View Job Code Telephone Interview Questions

**Purpose:** View Job Code Telephone Interview Questions
**Data Source:** Qry Job Codes and Telephone Interview Question Categories List

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- Label76 → =\
- QuestionCategoryList
- TI Question Category ID → TI Question Category ID
- Job ID → Job ID

**Actions:**
- Tahoma
- AddTelephoneInterviewQuestions
- CloseForm

### View Job Code Training Modules and Sessions

**Purpose:** View Job Code Training Modules and Sessions
**Data Source:** Qry Job Codes and Training Module and Session Types List

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- Label76 → =\
- TrainingTypeList
- Training Type ID → Training Type ID
- Job ID → Job ID

**Actions:**
- Tahoma
- AddTrainingModulesorSessions
- CloseForm

### View Job Code Training Modules

**Purpose:** View Job Code Training Modules
**Data Source:** Qry Job Codes and Training Module Types List

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- Label76 → =\
- TrainingTypeList
- Training Type ID → Training Type ID
- Job ID → Job ID

**Actions:**
- Tahoma
- AddTrainingModulesor
- CloseForm

### View Other Applicants Filled Positions

**Purpose:** Choose People List
**Data Source:** Unbound

**Input Fields:**
- Tahoma
- Tahoma
- Tahoma
- ApplicationList

**Actions:**
- Tahoma
- CloseForm

### View Telephone Interview Question Responses

**Purpose:** Frm Edit Telephone Interview Question Responses
**Data Source:** Qry Edit Telephone Interview Question Responses

**Input Fields:**
- Calibri
- Applicant → Applicant
- Job → Job
- Pay Point → Pay Point
- Telephone Interviewer → Telephone Interviewer
- Telephone Interview Date → Telephone Interview Date
- Application ID → Application ID
- Telephone Interview Question Category → Telephone Interview Question Category
- Telephone Interview Question → Telephone Interview Question
- Telephone Interview Question Detail → Telephone Interview Question Detail
- ... and 1 more

**Actions:**
- Calibri
- CloseForm
- PrintInterview

### SubFrm Application Assessments

**Purpose:** Application Assessments
**Data Source:** Application Assessments

**Input Fields:**
- Assessment Type ID → Assessment Type ID
- Assessment Score → Assessment Score
- Application Assessment ID → Application Assessment ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Application Considerations - Edit

**Purpose:** Application Considerations - Edit
**Data Source:** Application Considerations - Edit

**Input Fields:**
- Application Consideration ID → Application Consideration ID
- Application Status Notes → Application ID
- Job ID → Job ID
- Delete It → Delete It

**Actions:**
- MS Sans Serif

### SubFrm Application Considerations

**Purpose:** Application Considerations
**Data Source:** Application Considerations

**Input Fields:**
- Application Consideration ID → Application Consideration ID
- Application Status Notes → Application ID
- Application Status → Job ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Application Status History

**Purpose:** Application Status History
**Data Source:** Application Status History

**Input Fields:**
- Application Status ID → Application Status ID
- Application Status History ID → Application Status History ID
- Date Status Changed → Date Status Changed
- Status Modified By → Status Modified By
- Application Status → =[Application Status ID].[Column](1)
- Application Status Notes → Application Status Notes

**Actions:**
- MS Sans Serif

### SubFrm Job Code Pre Appointment Documents NOT in List

**Purpose:** Telephone Interview Questions
**Data Source:** Temp Job Code Pre Appointment Documents NOT in the List

**Input Fields:**
- Pre Appointment Document Category ID → Pre Appointment Document Category ID
- Pre Appointment Document ID → Pre Appointment Document ID
- Add it → Add it
- Pre Appointment Document → Pre Appointment Document

**Actions:**
- MS Sans Serif

### SubFrm Job Code Pre Appointment Documents

**Purpose:** Pre Appointment Documents
**Data Source:** Qry Job Code Pre Appointment Documents

**Input Fields:**
- Pre Appointment Document → Pre Appointment Document
- Job Code Pre Appointment Document ID → Job Code Pre Appointment Document ID
- Sort Order → Sort Order
- Pre Appointment Document Category ID → Pre Appointment Document Category ID
- Source → Source
- Version → Version
- Quantity → Quantity
- Cost → Cost

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Job Code Telephone Interview Questions NOT in List

**Purpose:** Telephone Interview Questions
**Data Source:** Temp Job Code Telephone Interview Questions NOT in the List

**Input Fields:**
- TI Question Category ID → TI Question Category ID
- Telephone Interview Question → Telephone Interview Question
- Telephone Interview Question Detail → Telephone Interview Question Detail
- Telephone Interview Question ID → Telephone Interview Question ID
- Add it → Add it

**Actions:**
- MS Sans Serif

### SubFrm Job Code Telephone Interview Questions

**Purpose:** Telephone Interview Questions
**Data Source:** Qry Job Code Telephone Interview Questions

**Input Fields:**
- TI Question Category ID → TI Question Category ID
- Telephone Interview Question → Telephone Interview Question
- Job Code Telephone Interview Question ID → Job Code Telephone Interview Question ID
- Telephone Interview Question Detail → Telephone Interview Question Detail
- Job ID → Job ID

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Job Code Training Modules NOT in List

**Purpose:** Telephone Interview Questions
**Data Source:** Temp Job Code Training Modules NOT in the List

**Input Fields:**
- Training Module ID → Training Module ID
- Module → Module
- Training Type ID → Training Type ID
- Training Course ID → Training Course ID
- Add it → Add it
- Sort Order → Sort Order

**Actions:**
- MS Sans Serif

### SubFrm Job Code Training Modules

**Purpose:** Telephone Interview Questions
**Data Source:** Qry Job Code Training Modules

**Input Fields:**
- Training Type ID → Training Type ID
- Training Type → Training Type
- Job Code Training Module ID → Job Code Training Module ID
- Job ID → Job ID
- Course → Course
- Module → Module
- Sort Order → Sort Order

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Job Code Training Sessions NOT in List

**Purpose:** Telephone Interview Questions
**Data Source:** Temp Job Code Training Sessions NOT in the List

**Input Fields:**
- Training Session ID → Training Session ID
- Session → Session
- Training Type ID → Training Type ID
- Training Course ID → Training Course ID
- Add it → Add it

**Actions:**
- MS Sans Serif

### SubFrm Job Code Training Sessions

**Purpose:** Telephone Interview Questions
**Data Source:** Qry Job Code Training Sessions

**Input Fields:**
- Training Type ID → Training Type ID
- Training Type → Training Type
- Job Code Training Session ID → Job Code Training Session ID
- Job ID → Job ID
- Course → Course
- Session → Session

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm People Emailing Lists

**Purpose:** People Emailing Lists
**Data Source:** People Emailing Lists

**Input Fields:**
- People Emailing List ID → People Emailing List ID
- People ID → People ID
- Emailing List → Emailing List

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm People Investigation Process Evidence

**Purpose:** Telephone Interview Questions
**Data Source:** SELECT [Temp Investigation Process Evidence].ID, [Temp Investigation Process Evi

**Input Fields:**
- People Disciplinary Investigation Process ID → People Disciplinary Investigation Process ID
- People Disciplinary Investigation Process Evidence ID → People Disciplinary Investigation Process Evidence ID
- Evidence → Evidence
- Evidence Location → Evidence Location

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm People Poor Performance Action Items

**Purpose:** People Poor Performance Action Items
**Data Source:** People Poor Performance Action Items

**Input Fields:**
- People ID → People ID
- People Poor Performance Action Item ID → People Poor Performance Action Item ID
- Date Recorded → Date Recorded
- Action → Action
- Reason → Reason
- Responsible Person → Responsible Person
- By When → By When

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm People Probabtion Interview Question Responses

**Purpose:** People Probabtion Interview Question Responses
**Data Source:** People Probabtion Interview Question Responses

**Input Fields:**
- Probation Interview Question → Probation Interview Question
- People Probation Interview ID → People Probation Interview ID
- Probation Interview Detail → Probation Interview Detail
- People Probation Interview Question Response ID → People Probation Interview Question Response ID
- Probation Interview Answer → Probation Interview Answer

**Actions:**
- MS Sans Serif

### SubFrm People Probabtion Interview Settling In Responses

**Purpose:** People Probabtion Interview Settling In Responses
**Data Source:** People Probabtion Interview Settling In Responses

**Input Fields:**
- Probation Interview Settling In Question → Probation Interview Settling In Question
- People Probation Interview ID → People Probation Interview ID
- Probation Interview Settling In Detail → Probation Interview Settling In Detail
- People Probation Interview Settling In ID → People Probation Interview Settling In ID
- Probation Interview Settling In Answer → Probation Interview Settling In Answer

**Actions:**
- MS Sans Serif

### SubFrm People Probation Interview Action Items

**Purpose:** People Probation Interview Action Items
**Data Source:** People Probation Interview Action Items

**Input Fields:**
- People ID → People ID
- People Probation Action Item ID → People Probation Action Item ID
- Date Recorded → Date Recorded
- Action → Action
- Reason → Reason
- Responsible Person → Responsible Person
- By When → By When

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm People REMS Modules

**Purpose:** People REMS Modules
**Data Source:** People REMS Modules

**Input Fields:**
- People REMS Modules ID → People REMS Modules ID
- People ID → People ID
- REMS Module → REMS Module

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm People Share Drive Access

**Purpose:** People Share Drive Access
**Data Source:** People Share Drive Access

**Input Fields:**
- People Share Drive Access ID → People Share Drive Access ID
- People ID → People ID
- Share Drive Access → Share Drive Access

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm People Three Plus One Feedback

**Purpose:** People Probation Interview Action Items
**Data Source:** People Three Plus One Feedback

**Input Fields:**
- People Three Plus One ID → People Three Plus One ID
- People Feedback ID → People Feedback ID
- Positive Feedback → Positive Feedback
- Needs Work → Needs Work
- Feedback Element → Feedback Element

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm People Three Plus One ISP Contract

**Purpose:** People Probation Interview Action Items
**Data Source:** People Three Plus One ISP Contract

**Input Fields:**
- People Three Plus One ID → People Three Plus One ID
- People ISP Contract ID → People ISP Contract ID
- KPA Weighting → KPA Weighting
- Key Performance Indicator → Key Performance Indicator
- KPI Weighting → KPI Weighting
- KPI Score → KPI Score
- Key Performance Area → Key Performance Area
- Calculated Score → =IIf([KPI Weighting]=0,0,[KPI Score]/100*[KPI Weighting])
- Total Calculated Score → =Sum(IIf([KPI Weighting]=0,0,[KPI Score]/100*[KPI Weighting]))

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm People Three Plus One KPI Measurement Criteria

**Purpose:** People Probation Interview Action Items
**Data Source:** People Three Plus One KPI Measurement Criteria

**Input Fields:**
- People Three Plus One ID → People Three Plus One ID
- People KPI Measurement ID → People KPI Measurement ID
- Focus Area → Focus Area
- Strategic Objective → Strategic Objective
- OpCo Member → OpCo Member
- Measurement → Measurement
- KPI → KPI
- Annual Target → Annual Target
- Quarter Target → Quarter Target
- Tolerance Level → Tolerance Level

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm People Training Module Summary

**Purpose:** People Training Module Summary
**Data Source:** Qry SubFrm People Training Module Summary

**Input Fields:**
- Total Training Modules per Job → Total Training Modules per Job
- Percent Scheduled → Percent Scheduled
- Scheduled → Scheduled
- Percent Completed → Percent Completed
- Completed → Completed
- Average Quiz → Average Quiz
- Average Assessment → Average Assessment

**Actions:**
- MS Sans Serif

### SubFrm Pre Appointment Documents

**Purpose:** Pre Appointment Documents
**Data Source:** Pre Appointment Documents

**Input Fields:**
- Pre Appointment Document → Pre Appointment Document
- Pre Appointment Document ID → Pre Appointment Document ID
- Default Document → Default Document
- Sort Order → Sort Order
- Pre Appointment Document Category ID → Pre Appointment Document Category ID
- Source → Source
- Version → Version
- Quantity → Quantity
- Cost → Cost

**Actions:**
- MS Sans Serif
- DeleteRec

### SubFrm Telephone Interview Questions

**Purpose:** Telephone Interview Questions
**Data Source:** Telephone Interview Questions

**Input Fields:**
- TI Question Category ID → TI Question Category ID
- Telephone Interview Question → Telephone Interview Question
- Telephone Interview Question ID → Telephone Interview Question ID
- Telephone Interview Question Detail → Telephone Interview Question Detail
- Default Question → Default Question
- Sort Order → Sort Order
- Do Not Print This Question → Do Not Print This Question

**Actions:**
- MS Sans Serif
- DeleteRec

### Reports

- **Calibri**: Rpt Onboarding Form (Source: Qry Report Application Onboarding Form)
- **Calibri**: Rpt Onboarding Form (Source: Qry Report Application Onboarding Form)
- **Calibri**: Report Application Status Ratio (Source: Qry Report Application Status Ratio)
- **Calibri**: Report Team Activity Detail (Source: Qry Report Blacklisted Applicants)
- **Calibri**: Rpt Development Journey Training Information (Source: Qry Development Journey Training Information)
- **Calibri**: Rpt Development Journey (Source: Qry Development Journey)
- **Calibri**: Daily Lead Summary (Source: N/A)
- **Calibri**: Report Regretted CV Not Suitable Info by Position (Source: N/A)
- **Calibri**: Rpt ISP Exception (Source: Qry ISP Exception)
- **Calibri**: Rpt ISP Individual (Source: Qry ISP Individual From Three Plus One Page)
- **Calibri**: Rpt ISP Individual (Source: Qry ISP Individual)
- **Calibri**: Rpt ISP Summary (Source: Qry ISP Summary)
- **Calibri**: Report Job Code Pre Appointment Documents (Source: Qry Report Job Code Pre Appointment Documents)
- **Calibri**: Rpt MeGRAPH Exception (Source: Qry MeGRAPH Exception)
- **Calibri**: Qry MeGRAPH (Source: Qry MeGRAPH)
- **Calibri**: Report Team Activity Super Summary (Source: Qry Report Number Applications by Job Code)
- **Calibri**: Rpt Onboarding Form (Source: Qry Report Onboarding Form)
- **Calibri**: Rpt Onboarding Form (Source: Qry Report Onboarding Form)
- **Calibri**: Report Team Activity Super Summary (Source: Qry SubFrm People Training Module Summary)
- **Calibri**: Rpt Probation Review (Source: Qry Probation Review)
- **Calibri**: Report Regretted CV Not Suitable Info by Position (Source: Qry Report Regretted CV Not Suitable Info by Position)
- **Calibri**: Report Team Activity Detail (Source: Qry Report Team Activity Detail)
- **Calibri**: Report Team Activity Summary (Source: Qry Report Team Activity Summary)
- **Calibri**: Report Team Activity Super Summary (Source: Qry Report Team Activity Super Summary)
- **Calibri**: Report Team Activity Time Summary (Source: Qry Report Team Activity Time Summary)
- **Calibri**: Report Application Status Ratio (Source: Qry Report Telephone Interview Question Responses)
- **Calibri**: Rpt Warnings (Source: Qry Warnings)
- **Calibri**: SubRpt Executive Daily Summary Applications Recruit by Stage (Source: Qry SubRpt Executive Daily Summary Applications Recruit by Stage)
- **Calibri**: SubRpt Executive Daily Summary New Applications by Position (Source: Qry SubRpt Executive Daily Summary New Applications by Position)
- **Calibri**: SubRpt Executive Daily Summary New Applications (Source: Qry SubRpt Executive Daily Summary New Applications)
- **Calibri**: SubRpt Executive Daily Summary Status Changes Recruit by Pos (Source: Qry SubRpt Executive Daily Summary Status Changes Recruit by Pos)
- **Calibri**: SubRpt Executive Daily Summary Status Prev Day by Pos (Source: Qry SubRpt Executive Daily Summary Status Prev Day by Pos)
- **Calibri**: SubRpt Executive Daily Summary Tot Apps Recruit by Position (Source: Qry SubRpt Executive Daily Summary Tot Apps Recruit by Position)
- **Calibri**: Report Application Status Ratio (Source: Qry SubRpt How Heard Statistics Hired)
- **Calibri**: Report Application Status Ratio (Source: Qry SubRpt How Heard Statistics Regret CV)
- **Calibri**: Report Onboarding Emailing Lists (Source: People Emailing Lists)
- **Calibri**: Report Onboarding REMS Modules (Source: People REMS Modules)
- **Calibri**: Report Onboarding Share Drive Access (Source: People Share Drive Access)
