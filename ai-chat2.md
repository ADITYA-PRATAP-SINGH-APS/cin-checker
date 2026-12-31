# FileSure CIN Checker — Chat Transcript

> Note: This Markdown file contains the user and assistant messages from this conversation about understanding the FileSure take-home assignment and drafting a coding prompt. It is a transcript of the messages available in this chat, not an export of the entire account's AI history.

---

## User

CIN checker

Thank you for applying to FileSure. This is your take-home project: one task, about 3 hours.

FileSure (filesure.in) holds the official records of every Indian company and LLP: master data, directors, financials, filings and the original MCA documents. A small team builds it with the best AI tools available.

Use AI. We expect it. We are not testing whether you can work without AI. We are testing how well you work with it: how you prompt it, how you check it, and what you make with it.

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
3. Your full AI chats. Every conversation you had with AI for this task, unedited. For Claude.ai or ChatGPT, share links to the chats, and also save each chat as a Markdown file (.md) in a folder named ai-chats in your repository. We read them to see how you prompt. Use a chat-export browser extension: it saves the whole chat as Markdown in one click. We need Markdown, not PDF or screenshots. Open the file and check it shows your own messages in full. Don’t ask the AI to write out the chat for you: that is a rewrite, not the chat. We can’t always open share links, and a chat we can’t read counts as not sent. For Claude Code, Cursor or another editor, export the chat history into that same folder.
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

---

## User

phale tu samaj kya h project or kya bnana h sab kutch dang s har possibility par then muje brief m samjio ok

## Assistant

Bhai, maine poora FileSure ka take-home assignment padha. Pehle iska actual purpose samajhte hain, phir kya banana hai, saare edge cases, architecture aur evaluation ko brief but properly break down karta hoon.

**Ye normal website banane ka task nahi hai.** Ye ek real-world business utility hai jisme tumhe Indian companies ke registration numbers ko intelligently validate aur decode karna hai.

### 1. Project actually hai kya?

Project ka naam rakh sakte ho **CIN Checker – Indian Corporate Identity Validator**.

India mein har registered company ka ek unique CIN (Corporate Identity Number) hota hai. LLP ka alag LLPIN hota hai.

Example:

`L17110MH1973PLC019786`

Ye random 21 characters nahi hain. Iske har part ka ek meaning hai.

Tumhara tool user se numbers lega aur unhe decode karke batayega:

- Number valid hai ya invalid.
- Agar invalid hai toh exact reason kya hai.
- Ye Company hai ya LLP.
- Company listed hai ya unlisted.
- Company kis state mein registered hai.
- Incorporation year kya hai.
- Company public, private ya kisi aur category ki hai.

Matlab user ko manually number decode nahi karna padega.

### 2. User website par kya karega?

Example user 5 records paste karega:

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
|---|---|
| L17110MH1973PLC019786 | Valid CIN |
| U74999DL2018PTC123456 | Valid format CIN |
| AAA-1234 | Valid format LLPIN |
| INVALID123 | Invalid – wrong length/format |
| L17110MH1973LLP019786 | Invalid – wrong company classification code |

Valid format ka matlab ye nahi ki company MCA par actually registered bhi hai.

Tumhara 3-hour assignment primarily **format validation + number decoding** ka hai, live MCA database se existence verification ka nahi.

Agar tum actual company existence check karna chahte ho, toh wo separate feature hoga jiske liye official data/API ya database chahiye.

### 3. CIN ka format kaise decode hoga?

21 characters:

`L17110MH1973PLC019786`

- `L` — Listing Status: L = Listed, U = Unlisted
- `17110` — 5-digit NIC industry classification
- `MH` — State: Maharashtra
- `1973` — Incorporation year
- `PLC` — Public limited company
- `019786` — ROC registration number

Common company type codes:

| Code | Meaning |
|---|---|
| PTC | Private Limited Company |
| PLC | Public Limited Company |
| OPC | One Person Company |
| GOI | Union Government Company |
| SGC | State Government Company |
| FLC | Foreign Public Company |
| FTC | Foreign Private Company |
| NPL | Section 8 / Non-profit company |

Kuch aur historical or less-common codes bhi hain, jaise GAP, GAT, ULL, ULT. Isliye checker mein sirf PTC aur PLC hardcode karke baaki sabko invalid nahi karna chahiye.

### 4. LLPIN ka format alag hai

Example: `AAA-1234`

LLPIN ka identifier CIN jaisa information encode nahi karta.

- AAA — Alphabetic identifier
- 1234 — Numeric registration sequence

LLPIN se company listing, state, incorporation year ya company type decode nahi hota.

Isliye LLPIN result mein ye dikhana chahiye:

- Valid LLPIN format
- Entity Type: LLP
- Listing Status: Not applicable
- State: Not encoded in LLPIN
- Incorporation Year: Not encoded in LLPIN
- Company Type: Not applicable

### 5. Checker mein kya-kya validate karna hoga?

| Check | Example error |
|---|---|
| Length 21 hai? | CIN must contain exactly 21 characters |
| First char L/U hai? | Invalid listing status |
| Industry code numeric hai? | Industry code must contain 5 digits |
| State code recognized hai? | Unknown state code: XX |
| Year 4 digits ka hai? | Invalid incorporation year |
| Year reasonable hai? | Year is outside the supported range |
| Company type recognized hai? | Unknown company type: XYZ |
| Registration number numeric hai? | ROC number must contain 6 digits |

LLPIN checks:

| Input | Expected |
|---|---|
| AAA1234 | Research whether to accept normalized form |
| AAA-1234 | Valid format |
| AA-1234 | Invalid – wrong prefix length |
| AAA-12AB | Invalid – suffix must be numeric |
| ABCDEFGH | Invalid – wrong format |
| Empty line | Ignore |
| `1234` | Invalid – not a CIN or LLPIN |

A good checker should also handle lowercase inputs and surrounding spaces.

Example:

` l17110mh1973plc019786 `

Trim and uppercase it before validation, but preserve the original input in results.

### 6. Website ka behaviour

- **Empty input:** Clear placeholder, sample numbers, helpful message. Empty Validate button can be disabled.
- **Wrong input:** Exact error reason, not just a red Invalid badge.
- **Mixed valid and invalid input:** Each line independently validated; one invalid record shouldn't fail the batch.
- **Mobile screen:** No horizontal overflow; result cards or responsive layout.
- **Very long input:** Thousands of lines shouldn't freeze UI. Use batch processing, reasonable limits and clear feedback.
- **Duplicates:** Preserve rather than silently remove.
- **Spaces / lowercase:** Normalize.
- **Unknown state/type/year:** Explain exact error.
- **Results:** Copy or export.

### 7. Ideal architecture

Recommended frontend-only application:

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

Tech stack:

| Technology | Purpose |
|---|---|
| React | UI components |
| TypeScript | Type safety |
| Vite | Build and development |
| CSS | Professional responsive design |
| Lucide | Icons |
| GitHub | Public code repository |
| Vercel | Free hosting |

Backend isn't necessary for format decoding.

### 8. Design direction

A professional corporate utility, not a flashy gaming UI:

- White or warm off-white background
- Dark charcoal typography
- Subtle maroon or gold accent
- Clear heading: CIN & LLPIN Checker
- Short description
- Large multiline textarea
- Validate button
- Sample input button
- Clear results table
- Valid/invalid status badges
- Summary: Total, Valid, Invalid, Company, LLP
- Copy results / Export CSV
- Responsive mobile layout
- No unnecessary animations

### 9. AI steering and submission

Deliverables:

| Deliverable | Requirement |
|---|---|
| Live website | Publicly accessible |
| GitHub repo | Public source code |
| AI chat exports | Original full conversations in Markdown |
| AI chat links | Shareable links |
| Demo video | 5 min ideally, max 10 min |

In video, explain:
- What you built
- How input becomes a result
- What could go wrong and how you checked it
- Your architecture decisions
- What you prompted AI to do
- What AI got wrong and how you corrected it

They may ask you to make a live change in the next round.

### 10. Scoring

| Category | Marks |
|---|---:|
| AI Steering | 35 |
| System Architecture | 20 |
| Functionality | 20 |
| Presentation | 15 |
| Design | 10 |
| Total | 100 |

Goal: a polished, accurate, useful tool that you can explain in an interview.

Important distinction: decoding a CIN is not the same as verifying an actual MCA record. Encoded state is not guaranteed to prove the company's current registered-office state.

**Bottom line:** This is a 3-hour frontend + parsing + validation + decoding + professional UI project. No dataset or AI chatbot is required inside the checker. AI is part of your development workflow.

---

## User

bhai is k liy dataset nhin lagega

## Assistant

Nahi bhai ❤️ **Is project ke basic version ke liye dataset ki zarurat nahi hai.**

Kyunki CIN ka format predefined rules par based hai, AI/ML prediction par nahi.

Dataset ki jagah ek chhoti static mapping file aur validation rules chahiye.

Example:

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

| Feature | Dataset needed? |
|---|---|
| CIN format validate karna | No |
| CIN decode karna | No |
| State identify karna | No, mapping enough |
| Company type identify karna | No, mapping enough |
| Actual company MCA par registered hai ya nahi | Yes, MCA data/API |
| Company name, directors, financials nikalna | Yes, MCA data/API |

**Recommendation:** Is assignment mein dataset download karne mein time waste mat karna. Rules-based checker banao.

Format ko valid bata sakte hain, lekin bina official database ke actual company existence guarantee nahi kar sakte.

---

## User

acha prompt dae abb or ha website ka frontend pls pls neon bright green etc etc Do not use: Inter/Fraunces defaults, purple gradients, glowing effects, card grids for every section, pill badges above headings, fake testimonials/stats, redundant subheadings, unrequested extra libraries, innerHTML with user input, hardcoded secrets/API keys, or auto-playing carousels without pause controls. Use whitespace and typographic hierarchy instead.

## Assistant

Bhai, ab AI ko ek proper detailed prompt denge jisme **functionality, CIN research, edge cases, architecture aur ek premium neon bright green frontend** sab included ho. Prompt English mein hai taaki coding AI requirements accurately follow kare.

Ye Cursor, Claude Code, ChatGPT ya kisi bhi coding AI mein paste kar sakte ho.

### Ready-to-use master prompt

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

### Advice

Manually check:
1. CIN rare company type codes
2. LLPIN's actual official format
3. Whether the site falsely claims MCA verification

Neon green + black should feel premium, not like a gaming dashboard. Lime accents, clean typography, and proper whitespace can look striking.

---

## User

bro make .md file of that chat

