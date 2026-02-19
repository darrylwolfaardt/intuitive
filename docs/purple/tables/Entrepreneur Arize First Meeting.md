# Table: Entrepreneur Arize First Meeting

**Primary Key:** Entrepreneur

## Fields

| Field | Type | Size | Required | PK |
|-------|------|------|----------|-----|
| Entrepreneur Arize First Meeting ID | Long | 4 | ✓ |  |
| Entrepreneur ID | Long | 4 |  |  |
| Date Interviewed | DateTime | 8 |  |  |
| Interviewed By | Text | 255 |  |  |
| Arize First Meeting Notes | Memo | - |  |  |
| Part I Q1 Share a Bit | Memo | - |  |  |
| Part I Q2 Belief System | Memo | - |  |  |
| Part I Q3 Vision | Memo | - |  |  |
| Part I Q4 Working Well | Memo | - |  |  |
| Part I Q5 Greatest Stress | Memo | - |  |  |
| Part I Q6 How Can Help | Memo | - |  |  |
| Part I Q7 Other Incubator | Boolean | 1 |  |  |
| Part I Q7 Other Incubator Text | Text | 255 |  |  |
| Part I Q8 Time Committment | Boolean | 1 |  |  |
| Part I Q8 Time Committment Text | Memo | - |  |  |
| Part I Q9A Attending Sessions | Boolean | 1 |  |  |
| Part I Q9A Attending Sessions Text | Memo | - |  |  |
| Part I Q9B Submitting Assignments | Boolean | 1 |  |  |
| Part I Q9B Submitting Assignments Text | Memo | - |  |  |
| Part I Q9C Paying Fee | Boolean | 1 |  |  |
| Part I Q9C Paying Fee Text | Memo | - |  |  |
| Part I Q10 Willing to Give Up | Memo | - |  |  |
| Part I Q11 Cover Business | Memo | - |  |  |
| OK to Continue | Boolean | 1 |  |  |
| Part II Q1 Biggest Purchases 1 | Text | 100 |  |  |
| Part II Q1 Biggest Purchases 2 | Text | 100 |  |  |
| Part II Q1 Biggest Purchases 3 | Text | 100 |  |  |
| Part II Q2 Biggest Invoices 1 | Text | 100 |  |  |
| Part II Q2 Biggest Invoices 2 | Text | 100 |  |  |
| Part II Q2 Biggest Invoices 3 | Text | 100 |  |  |
| Part II Q3 Greatest Challenge | Memo | - |  |  |
| Part II Q4 Sustain Business | Memo | - |  |  |
| Part II Q5 Who Do You Go To | Memo | - |  |  |
| Part II Q6 Current Weaknesses | Memo | - |  |  |
| Part II Q7 Overcome Weaknesses | Memo | - |  |  |
| Part II Q8 Current Strengths | Memo | - |  |  |
| Part II Q9 Achieve Success | Memo | - |  |  |
| Part II Q10 Learned From Success | Memo | - |  |  |
| Part III Q1 Type of Language | Long | 4 |  |  |
| Part III Q1 Type of Language Text | Memo | - |  |  |
| Part III Q2 Desire New Clients | Long | 4 |  |  |
| Part III Q2 Desire New Clients Text | Memo | - |  |  |
| Part III Q3 Level of Certainty | Long | 4 |  |  |
| Part III Q3 Level of Certainty Text | Memo | - |  |  |
| Part III Q4 Level of Blame | Long | 4 |  |  |
| Part III Q4 Level of Blame Text | Memo | - |  |  |
| Part III Q5 Raizcorp as Saviour | Long | 4 |  |  |
| Part III Q5 Raizcorp as Saviour Text | Memo | - |  |  |
| Part III Q6 Compelling Vision | Long | 4 |  |  |
| Part III Q6 Compelling Vision Text | Memo | - |  |  |
| Part IV Scouts Recommendation | Boolean | 1 |  |  |
| Part IV Scouts Recommendation Text | Memo | - |  |  |
| SSMA_TimeStamp | Binary | 8 | ✓ |  |
| Part V Researched Applicants Website | Long | 4 |  |  |
| Part V Applicant Does Not Compete as an Incubator | Boolean | 1 |  |  |
| Part V Applicant Does Not Train Business Courses | Boolean | 1 |  |  |
| Part V Applicant Does Not Do Business Coaching | Boolean | 1 |  |  |
| Part V Applicant Has No Intention To Compete | Boolean | 1 |  |  |
| Part V Applicant Does Not Have Website | Boolean | 1 |  |  |
| Part V Unearth Potential Conflicts | Boolean | 1 |  |  |
| Part FC FF Q1A Do To Build Business Strategy | Memo | - |  |  |
| Part FC FF Q1B How Do You Document Business Strategy | Memo | - |  |  |
| Part FC FF Q2A Prepared to Spend Time On Business | Memo | - |  |  |
| Part FC FF Q2B How Do We Know You Will | Memo | - |  |  |
| Part FC FF Q3A Work Life Balance | Long | 4 |  |  |
| Part FC FF Q3B Work Life Balance Reason | Memo | - |  |  |
| Part FC FF Q4A Good Bad Managers | Long | 4 |  |  |
| Part FC FF Q4B Good Bad Managers Reason | Memo | - |  |  |
| Part FC FF Q5 Tell About A Process | Memo | - |  |  |
| Part FC FF Q6 Someone Not Performing | Memo | - |  |  |
| Part FC FF Q7 Clients Only Want You | Memo | - |  |  |
| Part FC FF Q8 Do Something Properly | Memo | - |  |  |

## Indexes

- Entrepreneur Arize First Meeting$Entrepreneur ID
- Entrepreneur Arize First Meeting$PrimaryKey [PRIMARY KEY] [UNIQUE]
