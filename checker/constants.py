"""Constants for Indian CIN and LLPIN format validation.

NOTE ON HISTORICAL / VARIANT CODES:
State and company-type codes reflect commonly used Ministry of Corporate
Affairs (MCA) CIN formats. Several codes have historical, merged, or updated
variants (noted inline below). Always cross-check edge-case codes against
the official MCA master list / RoC registry before relying on them in
compliance filings.
"""

import re

MAX_LINES = 5000
MIN_INCORPORATION_YEAR = 1850
CIN_LENGTH = 21
LLPIN_LENGTH = 8

# Position 1 of a 21-character CIN.
LISTING_STATUS_CODES = {
    "L": "Listed",
    "U": "Unlisted",
}

# Positions 7–8 of a 21-character CIN (State / UT / RoC code).
STATE_CODES = {
    "AN": "Andaman and Nicobar Islands",
    "AP": "Andhra Pradesh",
    "AR": "Arunachal Pradesh",
    "AS": "Assam",
    "BR": "Bihar",
    "CG": "Chhattisgarh",  # Variant/older reference; verify alongside CT in MCA master list.
    "CH": "Chandigarh",
    "CT": "Chhattisgarh",  # Primary MCA RoC code for Chhattisgarh.
    "DD": "Daman and Diu",  # Historical; merged with DN into a single UT in Jan 2020.
    "DL": "Delhi",
    "DN": "Dadra and Nagar Haveli",  # Historical; merged with DD into a single UT in Jan 2020.
    "GA": "Goa",
    "GJ": "Gujarat",
    "HP": "Himachal Pradesh",
    "HR": "Haryana",
    "JH": "Jharkhand",
    "JK": "Jammu and Kashmir",
    "KA": "Karnataka",
    "KL": "Kerala",
    "LA": "Ladakh",  # UT formed in 2019; verify active RoC issuance against MCA master list.
    "LD": "Lakshadweep",
    "MH": "Maharashtra",
    "ML": "Meghalaya",
    "MN": "Manipur",
    "MP": "Madhya Pradesh",
    "MZ": "Mizoram",
    "NL": "Nagaland",
    "OD": "Odisha",  # Updated code replacing historical OR; verify per filing date.
    "OR": "Odisha",  # Historical MCA code retained on older CINs.
    "PB": "Punjab",
    "PY": "Puducherry",
    "RJ": "Rajasthan",
    "SK": "Sikkim",
    "TG": "Telangana",  # Former/alternative code; verify alongside TS in MCA master list.
    "TN": "Tamil Nadu",
    "TR": "Tripura",
    "TS": "Telangana",  # Active MCA code for newer registrations; verify alongside TG.
    "UK": "Uttarakhand",  # Alternative reference; verify alongside UR and UT in MCA records.
    "UP": "Uttar Pradesh",
    "UR": "Uttarakhand",  # Historical MCA code retained on older CINs.
    "UT": "Uttarakhand",  # Updated MCA code replacing UR; verify per filing date.
    "WB": "West Bengal",
}

# Positions 13–15 of a 21-character CIN (Company Type / Class code).
COMPANY_TYPE_CODES = {
    "PLC": "Public Limited Company",
    "PTC": "Private Limited Company",
    "OPC": "One Person Company",
    "GOI": "Government of India (Central Govt.) Company",
    "SGC": "State Government Company",
    "NPL": "Not-for-Profit Company (Section 8)",
    "FTC": "Subsidiary of Foreign Company (Private)",
    "FLC": "Financial Lease Company (Public)",  # Rare/legacy; verify against MCA master list.
    "ULL": "Public Company with Unlimited Liability",
    "ULT": "Private Company with Unlimited Liability",
    "GAP": "General Association (Public)",  # Guarantee/association; verify against MCA master list.
    "GAT": "General Association (Private)",  # Guarantee/association; verify against MCA master list.
}

# Compiled format regexes.
CIN_REGEX = re.compile(r"^([LU])(\d{5})([A-Z]{2})(\d{4})([A-Z]{3})(\d{6})$")
LLPIN_REGEX = re.compile(r"^([A-Z]{3})-(\d{4})$")
FCRN_REGEX = re.compile(r"^F\d{3,8}$")

# Non-ASCII dash characters commonly introduced by Word, PDFs, or emails.
NON_STANDARD_DASHES = {
    "\u2010": "hyphen (U+2010)",
    "\u2011": "non-breaking hyphen (U+2011)",
    "\u2012": "figure dash (U+2012)",
    "\u2013": "en-dash (U+2013)",
    "\u2014": "em-dash (U+2014)",
    "\u2015": "horizontal bar (U+2015)",
    "\u2212": "minus sign (U+2212)",
}

# Characters that look like digits when mistyped in numeric positions.
DIGIT_LOOKALIKES = {
    "O": "0",
    "o": "0",
    "I": "1",
    "i": "1",
    "l": "1",
}

# Characters that look like letters when mistyped in alphabetic positions.
LETTER_LOOKALIKES = {
    "0": "O",
    "1": "I",
}
