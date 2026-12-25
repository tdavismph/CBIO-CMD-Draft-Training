# Facts used in the CMD course

Every statement in the course about the Ghana project or the CMD Register comes from this sheet. The sheet was compiled on 25 December 2026 from four sources. Statements that rest on documents not seen (the project narrative, the IGHA handover deck, the budget workbook) are known only through the work plan's summary of them and are marked for review in each lesson.

Sources read:
- **WP**: Ghana hypertension and diabetes demonstration: work plan, February 2027 to July 2028 (draft of 14 December 2026), `tdavismph/cmd-register/docs/ghana-workplan.html`.
- **REG**: CBIO Cardiometabolic Disease Register, build 0.64, README and settings (`tdavismph/cmd-register`).
- **RT**: CBIO+ CMD Register Training, 72 lessons (`tdavismph/CMD-Register-Training`).
- **FC**: CBIO CMD flipcharts, Lessons A and B and the twelve monthly lessons, drafts of November 2026 (`tdavismph/cbio-cmd-flipcharts`).

## The Ghana project (WP)
- Partners: The Salvation Army (SA) Ghana and Impact Global Health Alliance (IGHA). A demonstration of CBIO+ on high blood pressure and type 2 diabetes.
- Place: one urban catchment in Accra (Nima and Mamobi), about 4,550 people, about 1,260 households, about 1,365 adults aged 35 or older (REG).
- Length: 18 months, February 2027 to July 2028. Five months of set-up, twelve months of field work (July 2027 to June 2028), then an endline survey and report.
- Study visit to KIKOP in Kenya (a CBIO+ maternal and child health partner since 2018) before the census; remote mentoring afterwards.
- Census after Eid al-Fitr (13 March to 17 April 2027), pausing for Easter. Community-entry meetings in the weeks before, with Salvation Army corps officers, the assembly member, the local chief, and imams and other Muslim leaders.

## Roles in Ghana (WP, RT)
| Ghana name | Generic name | Number | What the role does |
|---|---|---|---|
| Leader Neighbor | Care Group Volunteer | 48 | A volunteer with a modest stipend and a tablet, elected by the adults aged 35 or older of her or his own Neighbor Group. Serves about 26 households. Teaches the monthly Neighbor Group lesson, makes home visits, measures blood pressure, counsels, refers. Six hours a week or less. |
| Leader Neighbor Trainer (Trainer) | Care Group Promoter | 7 | A stipended community worker at the level of Ghana's Community Health Volunteers. Leads one Care Group of about seven Leader Neighbors, meets them twice a month, coaches them on home visits with the QIV checklist. Carries a portable router so that tablets can sync. |
| Promoter | Nurse supervisor | 2 | A nurse (Community Health Officer, CHO). Trains and supervises the Trainers, re-checks the highest blood pressure readings, does all finger-prick blood sugar tests, manages referrals with the clinics. Meets the Trainers monthly. |
| Field coordinator; Administrator | Project coordinator or manager | 1 | Runs the project day to day. The Administrator is the Register role that sets the map, settings, accounts and groups. |
| Survey supervisor | | 1 | Supervises the enumerators, walks the boundary, checks interview quality. |
| Enumerators | | 12 (6 pairs) | Paid survey workers who do the census and the baseline and endline KPC surveys. |
| Clinic staff | | | Confirm diagnoses, treat under the National Health Insurance Scheme (NHIS), record results in the Register, which closes the referral. |

- Neighbor Group: the roughly 26 households one Leader Neighbor serves. About 11 or 12 have a person who has, or is at risk of, high blood pressure or diabetes. About 15 do not.
- Care Group: about seven Leader Neighbors and their Trainer.
- A male Leader Neighbor needs a female Leader Neighbor nearby, since women should measure women's waists.

## The home visit schedule (REG, WP)
- **Monthly home visit**: every household with a person in care (diagnosed), at risk (one raised reading, or a raised diabetes risk score), or pregnant (until six weeks after the pregnancy ends).
- **Screening visit**: every other household, about three times a year. An adult aged 35 or older with a normal reading is due again after 120 days.
- **Monthly Neighbor Group meeting**: in the first half of the month the Leader Neighbor teaches the month's flipchart lesson to her 11 or 12 patients and their family members. Someone who misses it moves up the home visit list.
- **Care Group meeting**: twice a month, 90 to 120 minutes. The first teaches the month's lesson. The second reviews every open referral and problems.
- A household's card stays on the Today list until every member who is due has been visited.
- Order of the Today list: priority households first (a referral to follow up, a person not taking medicine, a reading that was high last time), then the other monthly visits, then screening visits.
- Steps of a visit in the Register: 1 Greet and ask about warning signs. 2 Diagnosis questions and blood pressure. 3 Medicine and the last commitment. 4 Ask, listen and share the counselling pages that fit. 5 Agree on one or two small actions. Flipchart Lesson A says: Ask, Check, Encourage, Refer.
- The Leader Neighbor is not a nurse: no diagnosis, no advice on doses, never tells anyone to stop a medicine.

## Blood pressure rules (REG; drafts for clinical review in Ghana)
- Raised: 140/90 or more. Blood pressure is taken seated, back supported, feet flat, bare arm at heart level, after five minutes of rest, no talking. Two readings one to two minutes apart, a third when the tablet asks.
- One raised reading in a person never diagnosed: "at risk", on the monthly list, and re-checked. 160/100 or more: the Promoter re-checks within 7 days. Below 160/100: the Leader Neighbor re-checks at the next home visit.
- A second raised reading on another day: routine referral to the clinic.
- 180/110 or more: prompt referral. Any warning sign now: emergency, same day. Any raised reading in pregnancy: referral (160/110 or more in pregnancy: emergency).
- Warning signs: a severe headache, chest pain, breathlessness, a sudden change in sight, weakness or numbness on one side, a drooping face, trouble speaking, confusion.
- No new routine referral for a person seen at the facility in the last 30 days.

## Blood sugar rules (REG; drafts for clinical review)
- Every adult aged 35 or older with no diabetes diagnosis has a finger-prick test, done by the Promoter at the Neighbor Group's monthly meeting. Lay volunteers may not draw blood under Ghanaian rules (WP).
- Priority label (order and follow-up only): raised African Diabetes Risk Score (age, waist, hypertension), a parent, brother or sister with diabetes, or told before that sugar was high.
- Values (mmol/L): fasting 7.0 or more and random 11.1 or more are raised. A single reading does not diagnose diabetes: a raised reading is repeated fasting at a weekly morning session, and a second raised reading is referred for a laboratory test. 18.0 or more, or 11.1 or more with a danger sign: same-day referral. Below 3.9: low, give sugar now. Below 3.0: give sugar and refer the same day.
- Raised waist: 94 cm or more in men, 80 cm or more in women (draft).

## Targets (REG settings; "the narrative's targets")
Screened for blood pressure 95%. Aware (diagnosed) 70%. Linked to care 70%. Taking medicine daily 70%. Blood pressure controlled 55%. Tested for blood sugar 95%. People with diabetes linked to care 70%.

## Census (WP, RT)
- Twelve enumerators in six pairs, shifts of three hours, supervised by the Survey supervisor. Two days of training after self-paced Register lessons.
- Every household is registered and everyone listed. Each adult aged 35 or older is asked for consent, has blood pressure, waist and height measured, and answers the diabetes risk questions, family history, history of stroke or heart attack, and pregnancy. A phone number is recorded with consent. Children are counted only. Each household gets a GPS point.
- One call-back for each adult aged 35 or older who was away.
- The Survey supervisor walks and marks the project boundary first. The Register warns when a household falls outside it.
- After the census the Administrator sets 48 Neighbor Groups on the map (balanced by the number of adults aged 35 or older), then groups them into seven Care Group areas.
- Consent: recorded verbal consent at the census and again at the first home visit. Ghana's Data Protection Act, 2012 (Act 843).

## Surveys (WP)
- KPC survey (Knowledge, Practice and Coverage): about 300 adults aged 35 to 79, systematic sampling as the census proceeds, 40 minutes or less, at baseline and at endline (June to July 2028).
- Formative research after the baseline: most likely one or two Barrier Analysis studies (not yet decided).

## Group lessons (FC, REG)
Lessons A and B are for Leader Neighbors only. The twelve monthly lessons: 1 Two quiet conditions and the Four Helpers. 2 What is high blood pressure? 3 What is diabetes? 4 Know your numbers. 5 Less salt, and hidden salt. 6 Less sugar, more water. 7 The healthy plate. 8 Move more and keep a healthy weight. 9 Alcohol, tobacco, stress and sleep. 10 Medicine every day and every clinic visit. 11 Low sugar, high sugar and emergencies. 12 Family support.
The Four Helpers: check your numbers; eat well and move more; take your medicine every day; help each other at home.

## Supervision (WP, REG)
- Trainer: goes with two to four Leader Neighbors on home visits between meetings and scores the visit with the QIV checklist (Quality Improvement and Verification Checklist). In the first month of visits, goes with every Leader Neighbor on her first visits.
- Promoter: meets the Trainers monthly, reviews the Register's reports, and gives supportive supervision.
- The Register records where each visit was saved and lists households for spot checks.

## Sustainability (WP)
Salvation Army corps (congregations) are asked to carry volunteer recognition and health insurance premium support after the demonstration. Corps host support groups, cooking demonstrations and walking groups. Monthly totals only would go to the national health information system (DHIMS2).
