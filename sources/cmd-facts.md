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

## Added from four Ghana documents supplied on 25 December 2026

Sources: **NAR** Project narrative, version 8 (tracked changes accepted). **HD** IGHA internal handover deck, December 2026. **SK** Skills to Be Learned by Each Cadre, draft of 23 November 2026. **QA** Responses to Barbara's questions (from narrative version 8 and the budget workbook of 24 November 2026). Amounts of money and names of people in these documents are not used in the course.

### Goal and setting (NAR, HD)
- First application of CBIO+ to cardiometabolic disease. The goal: test whether CBIO+ can find undiagnosed high blood pressure and diabetes, link people to treatment at Salvation Army facilities, improve control of blood pressure and blood sugar, and change household diet and activity, at a cost low enough to scale. High blood pressure and diabetes are co-equal targets, handled in the same visits.
- NAR defines CBIO+ as the Census-Based, Impact-Oriented approach with Care Groups: "the Plus" is Care Groups.
- Planning estimates in NAR (to be replaced by Ghana STEPS 2023 figures and the project's own baseline): more than 30% of Ghanaian adults have high blood pressure, about 47% among the urban poor; up to about 70% in some urban populations do not know it. Type 2 diabetes about 6 to 9% of adults, about 8% in urban-poor Accra, about half undiagnosed.
- World figures quoted in HD from WHO fact sheets (2025) and WHO AFRO (2026): 82% of premature deaths from noncommunicable diseases are in low- and middle-income countries; raised blood pressure accounts for 25% of deaths from noncommunicable diseases; in the African Region up to 44% of adults aged 30 to 79 have high blood pressure, fewer than half are diagnosed and fewer than one in five have it controlled. Ghana STEPS Report 2023: noncommunicable diseases cause about 45% of deaths.
- The gap is not treatment capacity. It is case-finding and sustained behavior change at the household. Medicines are covered by the National Health Insurance Scheme (NHIS); some laboratory tests are not, so the project pays for the confirmatory blood sugar test.
- A catchment of about 4,550 people is roughly one urban CHPS zone (CHPS: Community-based Health Planning and Services, Ghana's community level of the health service).

### What differs from maternal and child health CBIO+ (HD slide 6)
- Risk-targeted visits: monthly for households with a patient or an adult at risk; about three a year for the rest, mainly to re-screen. Part of the reason was the small budget and the wish to give Leader Neighbors a stipend.
- A stipended frontline: the work is heavier and more clinical.
- Blood is handled by a clinical cadre: finger-prick tests by the Promoters; volunteers do blood pressure, waist and weight.
- The census is the first of the two blood pressure occasions needed to confirm a new case.
- Clinic staff use the same Register as the volunteers.

### Roles (NAR 4.1, HD 7 and 8, QA)
- NAR calls the nurses "CHO / Care Group Promoters" and the Leader Neighbor Trainers "Trainers". The course follows decision 1 (Leader Neighbor Trainer = Care Group Promoter; Promoter = nurse supervisor). This difference is flagged in REVIEW-NEEDED.md.
- Leader Neighbor: about 11 or 12 patient or at-risk households (15 at most) plus about 15 screening households; target 26 in all. Of the monthly households, about 10 have high blood pressure and about 2 diabetes (QA). A recheck surge is expected in the first two months as cases are found. Receives a tablet, a badge and T-shirt, in-village training, a yearly gift, public recognition and a modest monthly stipend. Chosen from adults aged 35 or older in the Neighbor Group; need not be a patient. Recruited partly through Salvation Army corps, but serves every household regardless of faith.
- Trainer: a two-week rhythm. In the first week she prepares and teaches the Care Group (about four to six hours). In the alternate week she goes with two to four Leader Neighbors on home visits to observe and coach, so each Leader Neighbor is coached about every other off-week. A little under 20.5 hours a month. Receives a stipend, health insurance premium for herself and family, a tablet and a work kit (raincoat, boots, torch, bag), and a monthly transport allowance. A bicycle is not provided (calculator of 25 December 2026).
- Promoters: salaries are contributed in kind by the health service. Finger-prick tests take most of the time they give to the project. Each Promoter has a tablet (calculator of 25 December 2026).
- Every Leader Neighbor, Trainer and Promoter has an automated blood pressure monitor. One scale for each Care Group. Six portable height measures for the census pairs.
- Tablets sync about twice a month through the Trainer's portable router. The Register asks the user to find Wi-Fi or to call when something urgent is unsent.

### Training cascade (QA)
1. Two SA Ghana staff attend a 10-day Care Group and CBIO+ training at KIKOP in Kenya.
2. Those staff, with the field coordinator, run a 5-day central training for the 7 Trainers and 2 Promoters.
3. Trainers train the 48 Leader Neighbors in their own area on the usual Care Group schedule (Lessons A and B, then a little at every meeting).
CMD-specific pieces: the Register (through the Register Training), the twelve group lessons, and hands-on skills (blood pressure, waist), which are taught in Ghana by local clinical staff.

### Skills by cadre (SK)
- Leader Neighbor: measure blood pressure (seating, five-minute rest, cuff size, two readings one to two minutes apart, a third if the two differ by more than about 10); recognise warning signs and arrange a same-day referral; follow the referral result the tablet shows and explain a raised reading without naming a diagnosis; measure waist and weight in private; ask about signs of high and low blood sugar and do the foot check; book untested adults for screening; look after the tablet and cuff; follow the steps of the visit in order; ask each question as written, tap the answer given and share only the page that opens; ask about daily medicine, record every reason and counsel on each reason without advising on the drug or dose; agree one or two small commitments and follow them up; keep information private and ask who may stay in the room; teach a flipchart lesson in sequence (game, attendance, story, pictures, activity, barriers, practice, commitments); keep the household list current.
- Trainer: all of these to the standard needed to teach and correct them; lead the two-weekly Care Group meeting; observe group lessons and home visits with the two QIVCs, score and give feedback; coach two to four Leader Neighbors in the alternate week; check blood pressure technique; review each referral; report to the Promoter monthly; handle absences, equipment faults, and a Leader Neighbor whose own reading is raised.
- Promoter: finger-prick blood sugar test, infection prevention, sharps disposal; interpret and explain that a raised result needs a second test; repeat raised blood pressure readings; organise screening; manage the referral link and pace new referrals; train the Trainers (Lessons A and B, the practical session, the skills check); supervise the Trainers, including observing them with the QIVC; know the thresholds and the first response to an emergency or low blood sugar; read the Register reports with the Administrator and feed results back to the Care Groups.

### Referral rules as built into the Register (HD slide 9, NAR 4.2 and 4.4)
| Finding | What the Register does |
|---|---|
| Any warning sign, at any blood pressure | Same-day emergency referral; counselling is hidden |
| Pregnant woman, 140/90 or more on a single reading | Referral (160/110 or more: same day) |
| Not diagnosed, 140/90 or more on two occasions (the census counts as one) | Paced referral into clinic appointment slots |
| Not diagnosed, first reading 160/100 or more | Re-check within 7 days |
| 180/110 or more with no symptoms, not pregnant | Prompt referral, within days |
| Diagnosed, off treatment or reading still raised | Referral back to the clinic (no second occasion needed) |
| Off medicine only because the clinic is out of stock | A task for the Promoter, not a referral |
| Seen at a facility in the last 30 days | No new referral, unless a warning sign |
| Finger-prick blood sugar raised | Fasting re-test, then laboratory confirmation |
- Two readings are averaged; if they differ by more than about 10, a third is taken and the last two are averaged (NAR).
- Pacing: about a third of households are followed up each month in the first three months, so that new patients are spread out and the clinic is not overwhelmed.
- Review of referrals at each Care Group meeting (QA): the Trainer opens the referral list. Each referral shows its reason, its urgency and the days since it was made. It stays open until clinic staff record the consultation (which closes it and returns the clinic reading, results, diagnosis, medicines and next review date), or until the Trainer or Promoter closes it as declined or seen elsewhere. A Leader Neighbor cannot close a referral. For each open referral the Trainer and Leader Neighbor add a follow-up entry: has the person gone, the reasons for not going, the action agreed (a return visit, a companion from the corps). Emergency and prompt referrals, and any referral open more than 14 days, go on the Leader Neighbor's list until a follow-up is recorded.

### Expected yield: planning estimates, not results (NAR 5, HD 11)
| Stage | High blood pressure | Diabetes |
|---|---|---|
| Adults aged 35 or older | 1,365 | 1,365 |
| Screened or tested (95%) | 1,297 | 1,297 |
| Raised or screen-positive | 480 (37% of screened) | about 117 (9%) |
| Newly identified | 240 (half) | about 59 (half) |
| Started on treatment and retained to a first follow-up (70%) | 168 | about 41 |
| Controlled by endline | 92 (55% of treated) | about 21 (50%) |
Other targets: 70% of people with high blood pressure know their status; 70% take medicine as prescribed; 50% of adults do 150 minutes or more of moderate activity a week (baseline about 34%); adults meeting the "good nutrition" criteria up 20 percentage points.

### "Good nutrition" (NAR 4.5)
At least five servings of fruit and vegetables a day. Less salt: no salt added at the table, limited seasoning cubes and processed foods, aiming below 5 g a day. No more than one sugary drink a day, ideally none. Whole grains and local staples in place of refined starches where possible. Limited fried, highly processed or fatty foods. Enough water. Moderate portions.

### Partners (NAR 4.6, 4.7; HD)
- Salvation Army corps (congregations): a pool of volunteers; halls for meetings, training and screening; corps officers convene the opening meetings and endorse the census; corps members accompany referred adults to the clinic ("linkage companions"); corps host support groups, cooking demonstrations, salt-reduction commitments and walking groups; corps may carry volunteer recognition and insurance premiums afterwards. Service stays open to every household regardless of faith, and screening is never tied to church attendance.
- A Value-Based Care pilot led by the National Health Insurance Authority with PharmAccess and the Christian Health Association of Ghana (CHAG) runs in mission-sector facilities. The project plans to ask CHAG about sharing counselling materials. The Salvation Army's Accra facilities are not part of the pilot.
- Health information: the project does not need its own DHIMS2 account. Steps: confirm the clinic already reports monthly; agree which community totals the district wants (adults screened, raised readings, referrals made and completed), never individual records; ask whether the clinic uses the WHO NCD eTracker; write data-sharing terms into the district agreement under the Data Protection Act, 2012 (Act 843). Keep the project's own records as a backup.
- Rules to work within: Nursing and Midwifery Council, Health Facilities Regulatory Agency, Ghana Health Service.
- Leader Neighbor stipend (corrected by the project lead, 25 December 2026): the three-month continuation at the lower rate comes after the 15-month period, and no other cost continues after those 15 months. The course reads this as: 12 months at the full rate (the calculator's figure), the Trainer stipend, transport allowance and Promoter support for 15 months, then the Leader Neighbor stipend alone for 3 more months at a lower rate that local sources could keep paying, to test whether volunteers continue. Not confirmed: whether the full rate runs 12 or 15 months, and whether the 3 months fall inside the 18-month project or after it. The lessons say neither. The calculator (25 December 2026) labels the 3 months "at the end of the project" and has zero months "after the project ends"; narrative version 8 says "in the demonstration's final three months".
- NAR suggests following blood pressure trends in a similar comparison population to help show causation, if funds allow.

### Open decisions listed in HD (December 2026)
Census in January or after Eid; whether to add a yearly kidney test and who pays; bicycle or transport allowance for Trainers (since decided: a transport allowance); tablet model; who carries out the clinical review of content and thresholds; review of the Twi and Hausa drafts; who holds the Administrator and Translator roles. Everything is built and nothing has been field-tested.

## The census in the CMD Register, in more detail (Register Training lessons E.1 to E.5, S.4, 5.3 to 5.8, 2.11, 3.2)
- Enumerators work in pairs: one asks and measures, the other types. The pair touches "Start a new household" at each door.
- Before knocking they record the location of the house (GPS) and describe the place in words, because many houses share one compound: "The location shows the compound. Your words show which door."
- The Survey supervisor walks the edge of the area and marks points; the Register joins them into a red boundary line on every map. Pairs do not wait: they start in the middle while the edge is being walked. Until the line is closed it is drawn broken and gives no warning. A house outside the line carries the label "Outside the project area: ask the supervisor"; it can still be recorded. The Administrator can also set or change the boundary.
- The map's background (buildings, streets, landmarks) is fetched for a chosen rectangle (at most about 25 square kilometres) by the Administrator, with a connection.
- "What did you find?" has eight choices, among them: an adult is home and can talk; an adult is home but cannot talk now; nobody home; only children are home; the only adult home is too ill or unable to answer; they refuse; vacant, or not a home. Every door visited is recorded, with what was found.
- Only an adult aged 18 or older who lives there can answer for the household. A visitor or a house help who does not live there cannot. A child is never asked the questions, and the pair does not go inside; the house goes to the Call-backs list with the best time to come back.
- The Register shows the words to say before the interview (who the pair works with, what will be asked and measured, that the family may say no). They are read as written. Then: "They agree" or "They do not agree". Each adult answers "Would you agree to take part?" with Yes, Census only, or No.
- Recorded for the household: head of household; every adult who lives there, with name, age, sex and whether here now or out; whether the health insurance card is active; the number of children under 18 (counted only).
- For each adult aged 35 or older who agrees: told by a health worker of high blood pressure (and taking medicine now)? diabetes? stroke? heart attack? a parent, brother or sister with diabetes? sugar ever said to be high? pregnancy for women under 50. Then two blood pressure readings, height and waist. Position: seated for five minutes, back supported, feet flat, legs not crossed. Then a phone number and agreement to messages, each person answering for themselves.
- The Register shows the average reading and the words to say about the result. Raised and below 160/100: "a volunteer from the project will visit in the next few months to check it again". 160/100 or more: "a nurse from the project will come in the next few weeks". 180/110 or more, a warning sign, or raised in pregnancy: the Register makes a referral. Enumerators never add advice of their own.
- An adult aged 35 or older who is out: the household is completed for those at home and goes to the Call-backs list for one more visit. A refusal is recorded and needs no second visit; the pair thanks the person and leaves. A vacant building is recorded too.
- The Survey supervisor checks completed records daily, the list of households outside the boundary, and a report for each enumerator (forms filled, interview times, answers ticked too quickly).
- After the census: the Administrator sets the Neighbor Groups from the census locations, balanced by adults aged 35 or older; households outside the boundary are left out. Fixed groups can be changed only by the Administrator after typing the PIN again; the Register records who changed what and when and shows which households would move. Then Care Group areas (one for each Trainer; "Suggest areas"), then the Leader Neighbor chosen by each group is recorded. A woman's waist should be measured by a woman, so the Register warns when a man is chosen and no neighbouring group has a woman Leader Neighbor.
- After the census, a Leader Neighbor or Trainer adds a new household with "Add a household": name, sex and age of the head, the location, and how to find the house. The place decides the Neighbor Group. The new household waits for the Trainer to confirm it. One that lies in another group is passed to that Leader Neighbor; one in another Trainer's area goes to the Administrator. "Not a household here" removes a wrong entry.
- On a Leader Neighbor's map an orange square is a household on monthly visits and a green square is a screening household. The map never shows by colour who has high blood pressure or diabetes.

## The KPC survey in the CMD Register (README builds 0.32 to 0.34; Register Training 5.10; `src/kpc.js`)
- An independent survey by the census Enumerator pairs of one adult aged 35 to 79 in each sampled household, chosen at random by the tablet. About 35 minutes. Leader Neighbors, Trainers and the clinic never receive the answers. The Survey supervisor or the Administrator supervises it; a Promoter does not, because the survey measures her own Care Groups.
- Sections: about you; what people know; twelve true-or-false statements on common beliefs; tobacco and alcohol; food; physical activity; blood pressure history; blood sugar history; care for your condition; measurements (three blood pressure readings and the waist). No blood sugar test. Items follow WHO STEPS and GPAQ.
- Baseline during the census: every nth completed census household with an adult aged 35 to 79, counted for each pair from a different starting point; the interview opens when the census record is saved. The interval comes from the interviews wanted (300 by default), the households expected and the share with an adult aged 35 to 79. Set before the census starts. Later rounds (up to four dates): "Draw the sample" picks households and one adult in each at random from the Register.
- A person who answered "Census only" or "No" at the census is not drawn. (Census answers: Yes = questions and measurements now, later contact allowed; Census only = questions and measurements now, no contact afterwards; No = nothing recorded but the name.)
- Indicators (each by round, with a 95% confidence interval, Wilson method): ever had blood pressure measured; measured in the past 12 months; hypertension (measured 140/90 or more, or on medicine); of those with hypertension: previously diagnosed, on treatment, controlled; of those on treatment: controlled; ever had blood sugar measured; of those with diagnosed diabetes: on medication, blood pressure controlled; of those diagnosed: clinic visit in the past 3 months, advised on at least three of four lifestyle topics, used a traditional healer or herbal remedy; of those prescribed medicine: medicine seen at home, missed no doses in the past 7 days, without medicine in the past 30 days because of cost or stock-out; knowledge (no symptoms, two complications, two risk factors for diabetes, 10 of 12 statements, treatment for life, salt, two signs of stroke, hospital at once, signs that pass); practices (adds salt always or often, fewer than five servings of fruit and vegetables, insufficient activity under 600 MET-minutes a week, tobacco, six or more drinks on one occasion, raised waist).
- For three measures (blood pressure checked in the past 12 months, control on treatment, daily medicine-taking) the report sets the home-visit figure beside the survey's range and marks it when it lies outside.
- Quality check by pair: interviews done, refused, to do; shortest, average, longest; readings ending in 0; flags (under 15 minutes; a section of four or more questions under 4 seconds a question; three readings and waist under 4 minutes; all twelve statements the same answer; three identical readings; overlap with the pair's previous interview).

## Answers from the project lead, 25 December 2026
- Ghana will not paint or post numbers on houses. Each household has a GPS coordinate and a description of where it is.
- Census pace for planning (decided by the project lead, 25 December 2026, replacing the earlier answer of 8 households a day for each pair): 10 households for each pair of enumerators in one 3-hour shift, plus 10 percent more shifts for return visits. Shifts for the pairs together = households / 10 x 1.1, rounded up. For Ghana: 140 census shifts, plus 59 shifts for the 300 baseline interviews of 35 minutes, 199 in all, about 34 for each of the 6 pairs (about 25 if a shift lasted 4 hours).
- Baseline counting rule agreed: a raised average reading at the census, or on medicine for high blood pressure. (The Register's routine report is stricter: diagnosed, or raised on two separate days; one raised reading is shown apart; control is counted among people on treatment for at least 90 days with a reading.)
- Modelled events averted are accepted for reporting. Register model (build 0.64): averted = person-years on treatment x yearly rate / 100 x (1 - RR^(fall in systolic / 10)); RR for major cardiovascular events 0.80 (0.77 to 0.83), for death 0.87 (0.84 to 0.91), from Ettehad and others, Lancet 2016;387:957-967; yearly rates 1.5 events and 2.0 deaths for every 100 people with hypertension (planning assumptions, set in Settings).

## The Budget Calculator's cardiometabolic defaults (cbio-igh/CBIOtools main, calculator dated 25 December 2026; run with `qa/_bc.mjs`)
The defaults follow the Ghana plan (narrative version 8 and the budget of 24 November 2026), as stated by the project lead. Prices are placeholders and are not quoted in the course.
- Shape: 4,550 people, 18 months, 3.6 people in a household, 1,264 households, 26.4 households for each Leader Neighbor, 48 Leader Neighbors, 7 Trainers, 2 Promoters, 1 field coordinator, 1,365 adults aged 35 or older, 58 tablets (Leader Neighbors, Trainers, Promoters and 1 spare), 58 blood pressure monitors (Leader Neighbors, Trainers, Promoters and the coordinator), 1,297 first blood sugar tests, 12 enumerators in 6 pairs, 34 three-hour shifts for each pair.
- Shares of the cash before the reserve: stipends and staff 37%, equipment 24%, census and surveys 8%, study visit 7%, blood sugar testing 7%, running costs 5%, training 4%, volunteer kits 3%, community activities 2%, clinic support 2%. Spent once: 55%. Cash in the first year: 83%. The reserve (8%) is applied to the implementing organization's lines only.
- Scenario 1 (5,400 people, 25 households each): 1,500 households, 60 Leader Neighbors, 9 Trainers, 72 tablets (73 with 2 spares), 72 monitors, total 16% larger.
- Change in the total from the defaults: 40 households each -18%; 12 months (6 months of full Leader Neighbor stipend, 9 of Trainer stipend and Promoter support) -17%; area 15% smaller -9%; no study visit -7%; no blood sugar testing -7%; Care Groups of 10 -4%; four people sharing a monitor -4%; no surveys -3%; 30 months (24 and 27) +34%; Care Groups of 10 with an area 10% smaller -8%; Care Groups of 10 with 3,900 people -10%.
- The downloaded workbook has no column for years: cost = unit cost x number of units, and months are inside the units. Recalculated in LibreOffice, its total equals the calculator's.

