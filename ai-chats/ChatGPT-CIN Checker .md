# CIN Checker Breakdown

**User:** Anonymous  
**Created:** 12/30/2026 14:18:01  
**Updated:** 12/31/2026 18:51:04  
**Exported:** 1/1/2027 12:47:26  
**Link:** [https://chatgpt.com/c/6b34c540-c1fc-83ec-bd57-b0231d384ff7](https://chatgpt.com/share/6b3759fe-ccd4-83ee-a187-3b6fb8735302)  

## Prompt:
30/12/2026, 14:18:01

CIN checker

Thank you for applying to FileSure. This is your take-home project: one task, about 3 hours.

FileSure (filesure.in) holds the official records of every Indian company and LLP: master data, directors, financials, filings and the original MCA documents. A small team builds it with the best AI tools available.

Use AI. We expect it. Claude, ChatGPT, Cursor, Copilot, anything you like. We are not testing whether you can work without AI. We are testing how well you work with it: how you prompt it, how you check it, and what you make with it.

There is one task. It takes about 3 hours. Send everything from the Send your work tab by Thursday, 31 December at 11:59 pm India time.

The task: build a CIN checker

Every Indian company has a 21-character Corporate Identity Number (CIN), for example L17110MH1973PLC019786. Every LLP has an LLPIN, for example AAA-1234. Build a web page where someone pastes a list of CINs and LLPINs, one per line, and gets back what each one means:

- Valid or not (and if not, exactly what is wrong)
- Company or LLP
- Listed or unlisted
- State
- Year of incorporation
- Company type (public, private, one-person company, government company, …)

Research the CIN format yourself. Then put the page online on any free host (GitHub Pages, Vercel, Netlify, …).

How we assess the project. AI steering 35 points, system architecture 20, functionality 20, presentation 15 and design 10. We use automated checks and AI to assess submissions and rank qualified projects for interview slots. Design it as if it were going live on filesure.in tomorrow, for CAs, lawyers and business owners. We will judge:

- How clear and pleasant it is to use, the first time, with no instructions
- Layout, typography, spacing and colour
- How it looks and works on a phone as well as on a laptop
- What it shows when the input is empty, wrong, or very long

What to send

1. Live link to the page. It must open for anyone, without signing in.
2. Code repository. A public GitHub link, with all your code pushed.
3. Your full AI chats. Every conversation you had with AI for this task, unedited. We read them to see how you prompt. For Claude.ai or ChatGPT, share links to the chats, and also save each chat as a Markdown file (.md) in a folder named ai-chats in your repository. Use a chat-export browser extension: it saves the whole chat as Markdown in one click. We need Markdown, not PDF or screenshots. Open the file and check it shows your own messages in full. Don’t ask the AI to write out the chat for you: that is a rewrite, not the chat. We can’t always open share links, and a chat we can’t read counts as not sent. For Claude Code, Cursor or another editor, export the chat history into that same folder.
4. A video where you show us your project, as you would in a live interview. About 5 minutes, 10 at most. How to make it is just below.

Without the AI chats and the video, the project is not reviewed.

The video: show us your project, as you would in a live interview

Imagine we are sitting across from you and we say, “Show us what you built.” Share your screen, turn your camera on, and talk us through it. About 5 minutes is enough, 10 at most.

We’d like to hear the story of your project:

- What you built. Open the page and use it, the way a customer would.
- How the parts connect. Trace one example from input to result. What could go wrong and how would you check it? You can use AI throughout. You don’t need to write or explain individual lines of code.
- The decisions you made. What did you choose, and why? What did you decide against?
- How you steered the AI. What did you ask for, and where did you have to change its direction?
- What the AI got wrong. Show us a real example.
- How you fixed it. How did you notice, and what did you do?

Talk to us, don’t read to us. In an interview you wouldn’t read your answers from a page, so please don’t do it here, and don’t ask AI to write a script. A few points on paper are fine. So are pauses, small mistakes and simple English. You built this, so nobody can explain it better than you.

If you read from a script, we can’t take your project forward, because we can’t tell what you understand.

The next round: live, with your AI tools

If we shortlist you, we meet for 30 minutes on a video call. You share your screen, and we ask you to change something in your own page, live, using whatever AI tools you like, while you talk us through it.

What we look at

- Does it work? We’ll paste in tricky numbers.
- Is it well designed? Would a first-time visitor understand it and enjoy it?
- How do you prompt? Clear asks, good context, steering the AI when it goes wrong, not just accepting its first answer.
- Do you understand what you built? Can you explain it simply?

phale tu samaj kya h project or kya bnana h sab kutch dang s har possibility par then muje brief m samjio ok

## Response:
30/12/2026, 14:18:10 · gpt-6

> **Searched 12 websites**
>
> 
>
> Worked for 12s

Bhai, maine poora FileSure ka take-home assignment padha. Pehle iska actual purpose samajhte hain, phir kya banana hai, saare edge cases, architecture aur evaluation ko brief but properly break down karta hoon.

**Ye normal website banane ka task nahi hai.** Ye ek real-world business utility hai jisme tumhe Indian companies ke registration numbers ko intelligently validate aur decode karna hai.

## 1\. Project actually hai kya?
[![MCA Name & Company Registration Explained](https://images.openai.com/static-rsc-4/rlc3vUahyYj094ZC0W9vpFkYa6zQ_1CjkJuEkLZn8llPW5g8crEMCT9-Bd40bAWAFmjkPEZHty062q8bg4QmsSnj2Mi30t-KUx5i6bkbJEiKow9aDmCUxeb4GnlCS5K6WmrgariTWpKGHL8zrjiSGa5_9TOV91zxbW9Ju4PfbMdAqb4LSN2dqA3ZJ3O5Wiwx?purpose=fullsize)](https://www.indiafilings.com/check-company-name-availability/understanding-fire-licenses-for-safety-compliance)

[![nuvo Software Reviews, Demo & Pricing - 2026](https://images.openai.com/static-rsc-4/hcUmWoEVrFP6bX8U1DJNMcel9o9SHVRoyBNCZpePXkKOeB08q5z8ugW_fr-BL0xAJvHUTeum7v3Esw7XIJJ7dFxO9rgt8xy2q6j-bqFECrdLgI6oWwR3QnS0JMGObYPDTjuwgJUF62Umaud9w-SbYoUBwRV2lPVjFm8drcPFS7lZ9RF8Uq6Gwp4yX0XZAUhP?purpose=fullsize)](https://www.softwareadvice.com/data-quality/nuvo-profile/)

[![Analyze Dashboard Design by Widle on Dribbble](https://images.openai.com/static-rsc-4/isrNhk2qnfRfJw2HO8ybxkl9DU5nLd3xnyXJje5JgekqFZOsHw4TmHn4msb9-X_p-AosKEkI4kmmItrv7CTMkoU-y9H0KZ1EmI5YxmE-za1c9W25kVF10mCELzFx3bcIm3nvAgLWWq9Byz9CWP4EJ4E8NeHMqGUmWFXadwKBmcOhyIbWtxDbFETU0gGYqpfC?purpose=fullsize)](https://dribbble.com/shots/22043914-Analyze-Dashboard-Design)

[![:: Legals |  ::](https://images.openai.com/static-rsc-4/ySwEAfhP0CPC1Olp0WMianeryl8MIO0VBvLtJPVP6tPaE3QmT6Qe6vZsGrj5vwXos5VtMLUG-ADNs7FEmC66AEQ4F__LLeo2yfFUyikIp_z46bi5xJckw3hipJG6kuqePjxI05a7BmZbJD8li8JHYbbk3x86QmYtZxj51ejtm4HVaaiI_6wcwAnTrmZYKDiz?purpose=fullsize)](https://ourevoke.com/legal)

[![Cherre Unveils a New UI for Data Observability and Validation](https://images.openai.com/static-rsc-4/iMhMM_HrMZOtzSVfbT9yDJJNR5-auft6UNocgqECRKUai7od08dJcZy9HerJHZq7sSWpfXQlKU8vC_ijd9Vuz3hgyEB34YFArf-9_7VeX8w4UQ8OoAZvIK5DqzvVGqgJVwaKxOwnGsa8kDleTAVzfOII5W90aH3LK6NH1blLBJGDeaIVf0mOGjuFU6GpQXrv?purpose=fullsize)](https://www.businesswire.com/news/home/20240514586996/en/Cherre-Unveils-a-New-UI-for-Data-Observability-and-Validation)

[![MatchX AI- Powered Data Quality Platform](https://images.openai.com/static-rsc-4/MBc5FIGc1subbEnKrrra6u5CAepDRMV5TXXddei6MyyqTX81enDheWxnWaNMouySMfsnw-YdOvcEunP8Fqwddof_PDLDM7kTaZVhMDGes2QE7KZMCclHOpwC065ZHvbJgJut-QLaxHE-OqqYzO_YuJ6Gl-12nsOsEkHkOrUb31sjN6zoHQUIAh6Qy7GwaS2i?purpose=fullsize)](https://ve3.global/matchx)

[![Regulatory Compliance and Validation with Aplos NCA](https://images.openai.com/static-rsc-4/8CF33ISWHq5tcVOamii0iWthC3wgttudcoQ9qLQqEWgwLz-PGMZkIJfE6ye31D6ytG3Jx2LOSjMfzormHQcJL1vWVixc1h9iUDn34jA3Xrs9SmMYgfOLLeLYN_oekF8n1gB5yKYJ_3N0sA7ww2nODt51n_RTt6Y4uuQZDZ3tyocEuGRtwIK47cblO_aU3yFT?purpose=fullsize)](https://aplosanalytics.com/blog/regulatory-compliance-and-validation-with-aplos-nca)

[![How to Validate Invoice Data: Complete Guide for Accountants and Finance Teams | ParseFlow AI](https://images.openai.com/static-rsc-4/2JWttKdVRBISblqyRgbmqpO8Y16gQ20nOG-3Ovm6Ns6ENDzh9r6RjP5hh5JJHkQsNE-UuLOr-HQWEExeoPAI-HaBFLWRq77IkF4YukWF9WROGg7CtzPCxEurwCp6AYwMqFON1JLVgutXLkwcKr5-MG_2GzEys8njr2Oiv8yUOW_R6AokrOv2ByWmoCoYmcOM?purpose=fullsize)](https://flowparse.io/guides/how-to-validate-invoice-data)

[![CDQ Cloud Platform | Data Quality Tools | CDQ](https://images.openai.com/static-rsc-4/k0011-4qTmqFMo6zq3fUpwP1Anpq3EgGXRb_38NU6SeCL7BPFvZZthU7YWiCMNopSxlGG61R9lEKMmy1rwAS753BqBLil5P5EJV0yLQRCdUuKazkxugjvSuP1mQ-h_poKKJRM21gCZPareBMLCK6Bm3dkLzAtdFwrRfugT4jjhQ2IMZbjt1YMC9m8RNjNnoJ?purpose=fullsize)](https://www.cdq.com/products/platform)

[![DataToInsights — AI Data Intelligence Platform](https://images.openai.com/static-rsc-4/PXlv5oThCnQpRamaeO8Nx16q0w9PZb9lKsGcZS7s4ehj1gsDsrHPTTT6xdNIIRvKNzhAFfWq1lHL7VHUb2JA0nH5UiXaGjCdP_KutZhym2USLGfN5ODFsvtbjJUziX4Bu9dBClritxgMU7RZqgEgWnSWkiczT7YoAn1OCKm-zx8XTHWomJMNyJqXdIyO9uxC?purpose=fullsize)](https://www.datatoinsights.ai/)

Project ka naam rakh sakte ho **CIN Checker - Indian Corporate Identity Validator**\.

India mein har registered company ka ek unique CIN (Corporate Identity Number) hota hai. LLP ka alag LLPIN hota hai.

Example\:

`L17110MH1973PLC019786`

Ye random 21 characters nahi hain. Iske har part ka ek meaning hai.

Tumhara tool user se numbers lega aur unhe decode karke batayega\:

- Number valid hai ya invalid.
- Agar invalid hai toh exact reason kya hai.
- Ye Company hai ya LLP.
- Company listed hai ya unlisted.
- Company kis state mein registered hai.
- Incorporation year kya hai.
- Company public, private ya kisi aur category ki hai.

Matlab user ko manually number decode nahi karna padega.

## 2\. User website par kya karega?
[![Company Verification API | MCA Check](https://images.openai.com/static-rsc-4/67A_YMMl8bhRYENu4XzjdynKPi9Tb4PHcDTXENMGMctHeIWMmVq4-moe6CSOcwMWSEv0hp2orxGLl7ci6FoLYFfiYqQiK_yUjjzVz23F2VuNZppu3jcATJUOV-QqCfLq5qUy1WpiGbB8doitOjVXtgphWtrJAnjCZPQVCFy25Iiuodum-yLx1lQ86sYRsOx7?purpose=fullsize)](https://gridlines.io/products/mca-api)

Example user 5 records paste karega\:

```text
L17110MH1973PLC019786
U74999DL2018PTC123456
AAA-1234
INVALID123
L17110MH1973LLP019786
```

Phir Validate button click karega.

Tumhara system har line ko independently check karega aur results show karega.

| Input | Result |
|--------|--------|
| L17110MH1973PLC019786 | Valid CIN |
| U74999DL2018PTC123456 | Valid format CIN |
| AAA-1234 | Valid format LLPIN |
| INVALID123 | Invalid - wrong length/format |
| L17110MH1973LLP019786 | Invalid - wrong company classification code |

(Important distinction)

Valid format ka matlab ye nahi ki company MCA par actually registered bhi hai.

Tumhara 3-hour assignment primarily **format validation + number decoding** ka hai, live MCA database se existence verification ka nahi.

Agar tum actual company existence check karna chahte ho, toh wo separate feature hoga jiske liye official data/API ya database chahiye.

## 3\. CIN ka format kaise decode hoga?

Official MCA data documentation aur government industrial survey documents mein CIN ka structure diya gaya hai. \[[\<table id="e1"\>](https://www.mcacdm.nic.in/docs/metadata.pdf?utm_source=chatgpt.com#page=1); [ASI Schedule](https://des.delhi.gov.in/sites/default/files/DES/generic_multiple_files/asi_instruction_manual_1.pdf?utm_source=chatgpt.com#page=24)\]

(21 characters)

Example\:

`L17110MH1973PLC019786`

**L**

**Listing Status**

L = Listed, U = Unlisted

**17110**

**Industry Code**

5-digit NIC industry classification

**MH**

**State**

MH = Maharashtra, DL = Delhi etc.

**1973**

**Incorporation Year**

Company registration year

**PLC**

**Company Type**

Public limited company

**019786**

**ROC Registration Number**

Last 6-digit registration sequence

### Company types kaun-kaun se ho sakte hain?

Common CIN type codes\:

| Code | Meaning |
|--------|--------|
| PTC | Private Limited Company |
| PLC | Public Limited Company |
| OPC | One Person Company |
| GOI | Union Government Company |
| SGC | State Government Company |
| FLC | Foreign Public Company |
| FTC | Foreign Private Company |
| NPL | Section 8 / Non-profit company |

Kuch aur historical or less-common codes bhi hain, jaise GAP, GAT, ULL, ULT. Isliye checker mein sirf PTC aur PLC hardcode karke baaki sabko invalid nahi karna chahiye. \[[ASI Schedule](https://des.delhi.gov.in/sites/default/files/DES/generic_multiple_files/asi_instruction_manual_1.pdf?utm_source=chatgpt.com#page=24); [ASI Schedule](https://des2.mahaonline.gov.in/files/survey/ASI_Manual_2023-24.pdf?utm_source=chatgpt.com#page=23)\]

## 4\. LLPIN ka format alag hai

(7 characters)

Example\:

`AAA-1234`

LLP ka identifier CIN jaisa information encode nahi karta.

| Part | Meaning |
|--------|--------|
| AAA | Alphabetic identifier |
| 1234 | Numeric registration sequence |

LLPIN se company listing, state, incorporation year ya company type decode nahi hota.

Isliye agar user LLPIN paste kare toh result mein ye dikhana chahiye\:

- Valid LLPIN format
- Entity Type: LLP
- Listing Status: Not applicable
- State: Not encoded in LLPIN
- Incorporation Year: Not encoded in LLPIN
- Company Type: Not applicable

Ye bahut important design decision hai. LLP ko galti se company ka data nahi dikhana. \[[State Codes and CIN Format Guide – How to Read a CIN Number \| Learning Center](https://learn.cspratik.com/docs/other-resources/state-codes-cin-format/?utm_source=chatgpt.com); [MCA21 Application](https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf?utm_source=chatgpt.com#page=24)\]

## 5\. Checker mein kya-kya validate karna hoga?

Yahi assignment ka sabse important technical part hai.

Sirf 21 characters count kar lena enough nahi hai. Different levels par validation karni hai.

### CIN validation

| Check | Example error |
|--------|--------|
| Length 21 hai? | CIN must contain exactly 21 characters |
| First char L/U hai? | Invalid listing status |
| Industry code numeric hai? | Industry code must contain 5 digits |
| State code recognized hai? | Unknown state code: XX |
| Year 4 digits ka hai? | Invalid incorporation year |
| Year reasonable hai? | Year is outside the supported range |
| Company type recognized hai? | Unknown company type: XYZ |
| Registration number numeric hai? | ROC number must contain 6 digits |

### LLPIN validation

| Input | Expected |
|--------|--------|
| AAA1234 | Maybe accept normalized form |
| AAA-1234 | Valid format |
| AA-1234 | Invalid - wrong prefix length |
| AAA-12AB | Invalid - suffix must be numeric |
| ABCDEFGH | Invalid - wrong format |
| Empty line | Ignore |
| `1234` | Invalid - not a CIN or LLPIN |

Ek achha checker lowercase inputs aur surrounding spaces bhi handle karega.

Example\:

`l17110mh1973plc019786`

Isko trim karke uppercase mein convert karna aur phir validate karna sensible hai.

Lekin **original input bhi results mein dikhana**, taaki user ko pata chale usne kya paste kiya tha.

## 6\. Har possible situation mein website ka behaviour

Ye assignment mein specifically important hai.

[![Empty State Designs (1) | Images :: Behance](https://images.openai.com/static-rsc-4/5KKSteT2QPgqbYsCJvmeV8O1ijnJjAOzF35TYhS-q9pF5GonFpu-7VTqKFb_mdueCAb__1l1iwrwqSG5VnLv6ZK8JdqR-QyKl-eU7cB0bx2Sb42vrtQEX1EyHbkCk96_9VCHs0VE9SXlyDyzfNKj5lZ9gAEsgUr0fZqrVfjmCovvjKnXFU0S99oJhuZC1GHs?purpose=fullsize)](https://www.behance.net/gallery/50910679/Empty-State-Designs/modules/301850125)

**Empty input**

Clear placeholder, example numbers aur helpful message. Empty Validate button disabled ho sakta hai.

---

[![Identify and describe errors to users - Access Guide](https://images.openai.com/static-rsc-4/qTL2wbYrjKVZ7e3McGI_3GJY6IdIWXkWfhVzUPrFOYamP4NRti5AMKR_7XpBORhGFg3QgQjThHHHb8tJhc79PHZZAYcV83ZyXFzkdkF3eFpwDnmetGvZO1RJa7KiOZ7NK5Ggk-KuLqHmRM4T7YAO3pPSRLzAzyQIh2GLsxqL8suSism_PJovEv7yFJ1Z3ooU?purpose=fullsize)](https://www.accessguide.io/guide/identify-errors)

**Completely wrong input**

Error ka exact reason dikhe. Sirf red Invalid badge nahi.

---

[![Mobile Responsive Table by Tyler Honeycutt on Dribbble](https://images.openai.com/static-rsc-4/NG3q3qBZILlkWjKdfMYM9CrsQy_o3GlQKbIR2aKv6DVhG6uqHh0s4q_NPjCHEAmICbRKn1Dg5k9X5qK5Qz9-hI-qR-Z-c_AdxpwNX1kG4WsTe2rgKUFPuo6hj0hnZnwiOEJ1D4dwWD3u15uDQTSsTv-k2jGVYLlwbLOHvtBoIZgCmBmAuQms5ANFPqMNvGCT?purpose=fullsize)](https://dribbble.com/shots/15436288-Mobile-Responsive-Table)

**Mixed valid and invalid input**

Har line ka independent result. Ek invalid record ki wajah se baaki fail nahi hone chahiye.

---

[![Code Export - Get Full Control of Your App’s Source Code](https://images.openai.com/static-rsc-4/ESJ4MyOJOmaaGdhhACJ1pD3x3xw9Ij11dthJsDBURNkvkHSOknsls62JIjkQf1DTIpEEl05OlfMtHUzUogmZmGJqLNSGI_WHNXmMLD8JwViiajKkgtbWryBbQ8Q7nbFioA7MBBnNst8u97ZqtwFxAWZ-Cy_a7LXdA-MqpO9Q3AkpruZpmx5SEbPbks0a1vMG?purpose=fullsize)](https://drapcode.com/code-export)

**Mobile screen**

Table horizontal overflow na kare. Result cards ya responsive layout ho.

---

[![UI Motion: Loading and Done!!! by Đinh Anh Minh  on Dribbble](https://images.openai.com/static-rsc-4/OegxgP2MgbXTkD7XSCmIHx4ZPTv0gNX76795qFxomp6XIPpyvAfjblVIVfASeHO8tjsGCmFCLj4farw10Ye_q4AiolaVhem2WFBGgnl2GJHBnuU2zGwunmpNmCcQVU-BnoqcKqQPjMIU3sP2863cY7lInLadylLkZjQCi9vc8OFT3lke3w6Grb9G9M8zIsE7?purpose=fullsize)](https://dribbble.com/shots/26197324-UI-Motion-Loading-and-Done)

**Very long input**

Thousands of lines paste karne par UI hang nahi ho. Batch processing, reasonable limits aur clear feedback ho.

Aur possibilities\:

- Duplicate CINs.
- Blank lines.
- Tabs or extra spaces.
- Lowercase characters.
- CIN aur LLPIN mixed input.
- Same number multiple times.
- Invalid state codes.
- Future incorporation year.
- Recognized but rare company types.
- Valid format but fake-looking registration numbers.
- Results ko copy ya export karna.

Duplicate entries ko silently remove karne ki jagah preserve karna better hai, kyunki user ne input mein jitni lines di hain, utni hi results expect kar sakta hai.

## 7\. Project ka ideal architecture kya hoga?

3-hour assignment ke liye main frontend-only application recommend karunga.

[![Building Stdout: A Local-First Developer Toolkit for Privacy-Focused Workflows - DEV Community](https://images.openai.com/static-rsc-4/AK2n1jjDbf765JbnmB39TqPYP7LqhPUUZ0eEVJcNcx3vsvqB5IsQbGBO7eXd8BAR-pJqQEIgNBQdWLv954BWkOj7Vb-gQ4V4NNHlfwuI00_7GszfAzbhmLl43hxSXbwsBgjl1LrJ4KLIhtOEurlZcD2XB_3WYQYSuoXlgV9sx-6-QktRuahzTO-JN_qdQ0GN?purpose=fullsize)](https://dev.to/cminhho/building-stdout-a-local-first-developer-toolkit-for-privacy-focused-workflows-1g33)

(Recommended architecture)

```text
User
  |
  v
React Web Interface
  |
  v
Input Parser
  |
  v
CIN / LLPIN Detector
  |
  v
Format Validator
  |
  v
CIN Decoder
  |
  v
Results + Error Messages
```

### Tech stack

| Technology | Purpose |
|--------|--------|
| React | UI components |
| TypeScript | Type safety |
| Vite | Build and development |
| CSS | Professional responsive design |
| Lucide | Icons |
| GitHub | Public code repository |
| Vercel | Free hosting |

Backend ki zarurat nahi hai, kyunki CIN aur LLPIN ke structure ko decode karne ke liye local processing enough hai.

Iska advantage\:

- Fast response.
- No API dependency.
- No backend hosting cost.
- User ke pasted data ko server par bhejne ki zarurat nahi.
- Easily deployable.

## 8\. Website ka design kaisa hona chahiye?

Filesure ek professional company-record platform hai, toh website flashy gaming UI nahi honi chahiye.

[![Authox](https://images.openai.com/static-rsc-4/kDlGVJkqwgA2w4diKfMQMe_Dz5Gj1lp6SPSIZQIU2L81y6Zr7xQ8oXeucP8OlXabOCjzO13SwPHMG5nAcD_h5L169sYQEaka30cErndtjucTo95bpcDLurZmVeB6My9CiTH1gG6G5AZF6PFiJrYoqnziAqI0MXliOZle_4Nc6EKcw4HqfzbEfnD2Qo-C1oAx?purpose=fullsize)](https://authox.com/)

Meri recommendation\:

**Professional corporate utility design**

- White ya warm off-white background.
- Dark charcoal typography.
- Subtle maroon ya gold accent.
- Clear heading: CIN &amp; LLPIN Checker.
- Short description: Decode Indian corporate identification numbers instantly.
- Large multiline textarea.
- Validate button.
- Sample input button.
- Clear results table.
- Valid/invalid status badges.
- Summary: Total, Valid, Invalid, Company, LLP.
- Copy results / Export CSV.
- Responsive mobile layout.
- No unnecessary animations.

First-time user ko bina instructions ke samajh aa jana chahiye ki kya paste karna hai aur result kya milega.

## 9\. Assignment mein AI steering ke 35 marks kaise milenge?

Ye bahut important hai.

FileSure clearly bol raha hai ki wo sirf website nahi judge karega, **AI ke saath tumhara working process bhi judge karega.**

Tumhare deliverables\:

| Deliverable | Requirement |
|--------|--------|
| Live website | Publicly accessible |
| GitHub repo | Public source code |
| AI chat exports | Original full conversations in Markdown |
| AI chat links | Shareable links |
| Demo video | 5 min ideally, max 10 min |

AI chats ko edit ya rewrite nahi karna. Original conversations export karni hain.

Aur video mein tumhe khud explain karna hoga\:

- Kya banaya?
- Kaise kaam karta hai?
- Input se result kaise generate hota hai?
- AI ko kya prompt kiya?
- AI ne kya galat kiya?
- Tumne kaise check aur correct kiya?
- Architecture ke decisions kya the?

Interview mein wo tumse live change bhi karwa sakte hain.

## 10\. Sabse important scoring breakdown

| Category | Marks |
|--------|--------|
| AI Steering | 35 |
| System Architecture | 20 |
| Functionality | 20 |
| Presentation | 15 |
| Design | 10 |
| Total | 100 |

Meri nazar mein tumhara goal sirf working checker banana nahi hona chahiye.

Tumhe ek aisa polished tool banana hai jo\:

- Real user ko useful lage.
- Accurate validation kare.
- Errors ko clearly explain kare.
- Mobile aur desktop par achha dikhe.
- Code understandable ho.
- Tum uska architecture interview mein explain kar sako.

### Ek important warning

CIN ke parts decode karna aur actual MCA record verify karna alag hai. State, type, year aur registration number structurally valid hone par bhi number MCA database mein registered na ho sakta hai. Isi tarah CIN ke encoded state ko current registered-office state ka guaranteed proof nahi maana chahiye.

Website par is distinction ko clearly show karna professional decision hoga.

Sources: MCA Corporate Data Metadata · MCA Company/LLP Master Data Help · Government CIN structure and company type codes

**Bottom line\:** Ye 3-hour ka frontend + data parsing + validation + decoding + professional UI project hai. Isme backend ya AI chatbot lagana zaroori nahi hai. Actual AI tumhare development workflow mein use hoga, checker ke andar nahi.

Deadline 31 December 2026 hai, toh 3 ghante mein core functionality aur deployment complete karke uske baad edge cases, design aur video par focus karna sensible rahega.

## Prompt:
30/12/2026, 14:21:54

bhai is k liy dataset nhin lagega

## Response:
30/12/2026, 14:21:59 · gpt-6

Nahi bhai ❤️ **Is project ke basic version ke liye dataset ki zarurat nahi hai.**

Kyunki CIN ka format predefined rules par based hai, AI/ML prediction par nahi.

### Dataset ki jagah kya chahiye?

Ek chhoti si static mapping file\:

```js
const states = {
  MH: "Maharashtra",
  DL: "Delhi",
  UP: "Uttar Pradesh",
  TN: "Tamil Nadu"
};

const companyTypes = {
  PLC: "Public Limited Company",
  PTC: "Private Limited Company",
  OPC: "One Person Company"
};
```

Aur validation ke rules.

### Dataset kab lagega?

| Feature | Dataset needed? |
|--------|--------|
| CIN format validate karna | No |
| CIN decode karna | No |
| State identify karna | No, mapping enough |
| Company type identify karna | No, mapping enough |
| Actual company MCA par registered hai ya nahi | Yes, MCA data/API |
| Company name, directors, financials nikalna | Yes, MCA data/API |

**Meri recommendation\:** Is assignment mein dataset download karne mein time waste mat karna. Rules-based checker banao.

Bas ek important cheez: hum format ko valid bata sakte hain, lekin bina official database ke ye guarantee nahi kar sakte ki actual company exist karti hai.

Agar chaho toh main CIN ka **official complete format, all state codes aur company type codes research karke** ek accurate validation specification bana sakta hoon, jisse AI ko code banane mein galti na ho.

## Prompt:
30/12/2026, 14:24:11

acha prompt dae abb or ha website ka frontend pls pls neon bright green etc etc Do not use: Inter/Fraunces defaults, purple gradients, glowing effects, card grids for every section, pill badges above headings, fake testimonials/stats, redundant subheadings, unrequested extra libraries, innerHTML with user input, hardcoded secrets/API keys, or auto-playing carousels without pause controls. Use whitespace and typographic hierarchy instead.

## Response:
30/12/2026, 14:24:15 · gpt-6

Bhai, ab AI ko ek proper detailed prompt denge jisme **functionality, CIN research, edge cases, architecture aur ek premium neon bright green frontend** sab included ho. Prompt English mein hai taaki coding AI requirements accurately follow kare.

Ye Cursor, Claude Code, ChatGPT ya kisi bhi coding AI mein paste kar sakte ho.

(Ready-to-use master prompt)

**document: **

# Project: FileSure CIN & LLPIN Checker

Act as a senior frontend engineer, product designer, data validation specialist, and AI-assisted software development partner.

Build a production-quality web application called **CIN Checker**, a utility for validating and decoding Indian Corporate Identity Numbers (CINs) and Limited Liability Partnership Identification Numbers (LLPINs).

This is a take-home assignment for FileSure (filesure.in). The application should feel like a polished, trustworthy business tool designed for Chartered Accountants, lawyers, company secretaries, business owners, and compliance professionals.

## 1. First, research and understand the problem

Before writing code, research the official Indian CIN and LLPIN formats using reliable sources, preferably MCA and government documentation.

Understand the structure of a 21-character CIN:

- First character: Listing status (L or U)
- Next 5 characters: Industry/activity classification code
- Next 2 characters: State code
- Next 4 characters: Incorporation year
- Next 3 characters: Company type code
- Final 6 characters: ROC registration number

Research and implement the supported company type codes, state codes, and known format variations carefully.

Do not assume that only PLC and PTC are valid company types.

Understand LLPIN separately. It has its own identification format and does not encode the same information as a CIN.

Do not fabricate official rules, registration records, or company information.

Clearly distinguish between:
- Structurally valid identifier
- Structurally invalid identifier
- Actual existence of a company in MCA records

The application validates and decodes identifiers. It must not claim to verify actual company registration unless an official database integration is available.

## 2. Functional requirements

Create a single-page application where users can paste multiple CINs and LLPINs, one per line.

Example:

L17110MH1973PLC019786
U74999DL2018PTC123456
AAA-1234
INVALID123
L17110MH1973LLP019786

Users should be able to:
- Paste multiple identifiers
- Validate all identifiers with one click
- Validate each line independently
- View decoded information for valid CINs
- View format-specific information for LLPINs
- See precise validation errors
- Copy results
- Export results to CSV
- Clear the input
- Load sample identifiers using a sample button

## 3. Validation logic

Implement proper validation instead of simply checking character count.

For CIN:
- Exactly 21 characters
- Valid listing status
- Industry code format
- Recognized state code
- Reasonable incorporation year
- Recognized company type code
- Six-digit ROC registration number

For LLPIN:
- Research the actual format before implementation
- Validate the expected alphabetic and numeric components
- Handle formatting variations only if justified by official rules

Input handling:
- Trim surrounding whitespace
- Normalize lowercase input to uppercase
- Handle blank lines
- Preserve the original input in the results
- Support mixed CIN and LLPIN inputs
- Preserve duplicates
- Never let one invalid identifier crash the whole batch

Provide specific error messages, such as:
- Incorrect length
- Invalid listing status
- Industry code must contain five digits
- Unknown state code
- Invalid incorporation year
- Unknown company type
- ROC number must contain six digits
- Invalid LLPIN structure

Avoid vague errors such as "Something went wrong" when the actual issue can be identified.

## 4. Result presentation

Display:
- Original input
- Normalized identifier
- Validation status
- Identifier type: CIN or LLPIN
- Listing status
- State
- Incorporation year
- Company type
- Industry code
- ROC registration number
- Detailed validation errors

For LLPIN, clearly display that state, year, listing status, and company type are not encoded in its identifier.

Provide a summary of:
- Total identifiers
- Valid identifiers
- Invalid identifiers
- Companies
- LLPs

Results should be readable, scannable, and useful to professionals.

## 5. UI and visual direction

Create a premium, distinctive, modern corporate utility interface.

The design should be memorable and visually bold without sacrificing usability.

### Color palette

Use:
- Neon bright green / electric lime as the primary accent
- Near-black or very dark charcoal for the main background
- White and soft gray for typography
- Muted gray for secondary information
- Restrained green accents for successful validation
- Carefully selected red tones for errors

Suggested colors:
- Background: #0B0D0B
- Primary accent: #B7FF00
- Main text: #F5F7F2
- Secondary text: #969B91
- Surface: #151815
- Border: #292E27

Neon green should be bold and intentional, not used to flood every element.

### Typography

Choose a distinctive, readable typeface.

Do not use Inter or Fraunces as default fonts.

Use strong typography hierarchy, generous whitespace, carefully controlled line lengths, and well-balanced font weights.

Use monospace typography selectively for CIN/LLPIN identifiers and technical information.

### Layout

Design a polished desktop and mobile experience.

The main interface should include:
- A clean navigation/header area with FileSure branding or a neutral product identity
- A strong main heading: "CIN & LLPIN Checker"
- A short, useful description
- A large multiline input area
- A clear primary Validate button
- A secondary Load Sample action
- A results area
- A compact summary of validation results
- Clear empty, loading, success, and error states

Use whitespace and typography rather than excessive boxes.

Results can use a clean professional table on desktop and responsive stacked rows or structured result layouts on mobile.

Do not make every section a card.

### Interaction and polish

Add:
- Subtle hover states
- Smooth but restrained transitions
- Clear button feedback
- Keyboard accessibility
- Visible focus states
- Helpful input placeholder text
- Responsive spacing
- Clear error and success indicators

Do not introduce decorative animations that distract from the tool's purpose.

## 6. Engineering requirements

Use React, TypeScript, Vite, and CSS.

Use existing project dependencies where possible.

Do not add unrequested libraries.

Keep the validation and decoding logic separate from the UI.

Suggested structure:

src/
  components/
  utils/
    cinValidator.ts
    llpinValidator.ts
    cinDecoder.ts
  data/
    stateCodes.ts
    companyTypes.ts
  types/
  App.tsx
  main.tsx
  styles/

Adjust the structure if a simpler or better architecture is justified.

Requirements:
- Clean, maintainable code
- Strong TypeScript types
- Reusable components
- No unsafe innerHTML usage with user input
- No hardcoded API keys or secrets
- No unnecessary backend
- No unnecessary API calls
- No unnecessary dependencies
- No fake company records
- No misleading claims about MCA verification

All processing should happen locally in the browser.

## 7. Edge cases

Handle:
- Empty input
- Only whitespace
- Blank lines
- Very long input
- Thousands of pasted identifiers
- Duplicate identifiers
- Lowercase identifiers
- Extra spaces
- Mixed CIN and LLPIN
- Malformed identifiers
- Unknown state codes
- Unsupported company type codes
- Invalid years
- Input containing unexpected symbols
- CSV export containing special characters

Set a reasonable batch size limit if needed and clearly explain it to the user.

The interface must remain responsive and must not freeze on large inputs.

## 8. Testing and quality assurance

Create test cases covering:
- Valid CIN
- Invalid CIN length
- Invalid listing status
- Invalid state
- Invalid company type
- Invalid year
- Invalid registration number
- Valid LLPIN
- Invalid LLPIN
- Mixed input
- Duplicate input
- Empty input
- Very large input

Research and verify the test identifiers before labeling them as officially valid.

Never blindly trust AI-generated CIN examples.

If a number is only syntactically valid but its official registration is unknown, describe it as format-valid rather than MCA-verified.

## 9. Important design restrictions

Do not use:
- Inter or Fraunces as default fonts
- Purple gradients
- Glowing effects
- Card grids for every section
- Pill badges above headings
- Fake testimonials or statistics
- Redundant subheadings
- Unrequested extra libraries
- innerHTML with user input
- Hardcoded secrets or API keys
- Auto-playing carousels without pause controls

Use whitespace and typographic hierarchy instead.

## 10. Deliverables

Build the complete working application.

Make sure:
- It runs locally
- The UI is polished
- Validation works
- Results are accurate
- CSV export works
- Mobile layout works
- No placeholder functionality remains
- No fake data is presented as real company information

Prepare the project for deployment on a free hosting platform such as Vercel or Netlify.

## 11. AI collaboration

Do not blindly implement assumptions.

If a CIN format rule or official code is uncertain, research it and explain the uncertainty.

Prioritize accuracy, usability, architecture, and visual quality.

Build a tool that looks ready to be integrated into FileSure tomorrow.

Before finishing, review the complete application as a real user would and fix any obvious usability, correctness, accessibility, or responsive-design issues.

### Bhai ek important advice

AI ko ye prompt dene ke baad uske first output ko blindly accept mat karna. FileSure specifically dekh raha hai ki tum AI ki galti pakadte ho ya nahi.

**3 cheezein manually check karna\:**

1. CIN ke rare company type codes ko AI ne galti se invalid toh nahi kar diya.
2. LLPIN ka actual format official source se verify kiya hai ya assumption liya hai.
3. Website syntactically valid number ko galti se actual MCA-verified company toh nahi bata rahi.

Aur neon green + black theme ko premium banana hai, gaming dashboard nahi. Lime accent, clean typography aur proper whitespace ka combination kaafi striking lagega.

## Prompt:
31/12/2026, 13:20:08

bro make .md file of that chat

## Response:
31/12/2026, 18:50:11 · gpt-6

Bhai, Markdown file bana di hai. ❤️

[Download FileSure CIN Checker Chat (.md)](sandbox:/mnt/data/filesure_cin_checker_chat.md)

Isse apne GitHub repository ke `ai-chats` folder mein rakh sakte ho.

- `filesure_cin_checker_chat.md`



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)
