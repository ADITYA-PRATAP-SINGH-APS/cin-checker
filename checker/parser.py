"""Pure-Python validator and parser for Indian CIN and LLPIN identifiers.

This module intentionally has ZERO Django imports so it can be unit-tested
and reused anywhere without a web framework.
"""

from datetime import date

from .constants import (
    CIN_LENGTH,
    COMPANY_TYPE_CODES,
    DIGIT_LOOKALIKES,
    FCRN_REGEX,
    LETTER_LOOKALIKES,
    LISTING_STATUS_CODES,
    LLPIN_LENGTH,
    MAX_LINES,
    MIN_INCORPORATION_YEAR,
    NON_STANDARD_DASHES,
    STATE_CODES,
)

_SURROUNDING_QUOTES = ('"', "'", "\u201c", "\u201d", "\u2018", "\u2019")


def clean_input(raw_line):
    """Trim whitespace, trailing Excel commas, and surrounding quotes.

    Returns (original_display, cleaned_raw_case, normalized_upper).
    Preserving cleaned_raw_case lets us detect lowercase 'l' used for '1'.
    """
    original = raw_line.rstrip("\r\n")
    text = original.strip(" \t")

    # Iteratively peel outer trailing commas, quotes, and spaces (e.g. '"AAA-1234",').
    for _ in range(4):
        updated = text.rstrip(",").strip(" \t")
        if len(updated) >= 2 and updated[0] in _SURROUNDING_QUOTES and updated[-1] in _SURROUNDING_QUOTES:
            updated = updated[1:-1].strip(" \t")
        elif updated and updated[0] in _SURROUNDING_QUOTES:
            updated = updated[1:].strip(" \t")
        elif updated and updated[-1] in _SURROUNDING_QUOTES:
            updated = updated[:-1].strip(" \t")
        if updated == text:
            break
        text = updated

    return original, text, text.upper()


def _format_position(start, end):
    return str(start) if start == end else f"{start}\u2013{end}"


def _make_error(segment, start, end, value, reason, hint=""):
    return {
        "segment": segment,
        "position": _format_position(start, end),
        "value": value,
        "reason": reason,
        "hint": hint,
    }


def _digit_lookalike_hint(raw_segment, start_pos):
    """Return a targeted hint if lookalike letters (O, I, l) appear in digits."""
    notes = []
    suggested = []
    all_fixable = True

    for offset, ch in enumerate(raw_segment):
        pos = start_pos + offset
        if ch.isdigit():
            suggested.append(ch)
        elif ch in DIGIT_LOOKALIKES:
            replacement = DIGIT_LOOKALIKES[ch]
            suggested.append(replacement)
            if ch == "l":
                notes.append(f"pos {pos}: lowercase 'l' used where digit '1' is expected")
            else:
                notes.append(f"pos {pos}: letter '{ch}' used where digit '{replacement}' is expected")
        else:
            all_fixable = False
            suggested.append(ch)

    if not notes:
        return ""
    hint = "; ".join(notes) + "."
    if all_fixable:
        hint += f" Did you mean '{''.join(suggested)}'?"
    return hint


def _letter_lookalike_hint(norm_segment, start_pos):
    """Return a targeted hint if digits like 0 or 1 appear in letter positions."""
    notes = []
    for offset, ch in enumerate(norm_segment):
        if ch in LETTER_LOOKALIKES:
            pos = start_pos + offset
            notes.append(f"pos {pos}: digit '{ch}' used where letter '{LETTER_LOOKALIKES[ch]}' is expected")
    return ("; ".join(notes) + ".") if notes else ""


def _validate_digits_segment(label, raw_seg, norm_seg, start_pos, end_pos):
    if norm_seg.isascii() and norm_seg.isdigit():
        return None
    length = end_pos - start_pos + 1
    hint = _digit_lookalike_hint(raw_seg, start_pos)
    if not hint:
        bad_chars = [ch for ch in norm_seg if not (ch.isascii() and ch.isdigit())]
        hint = f"Replace non-digit character(s) {', '.join(repr(c) for c in bad_chars)} with digits 0\u20139."
    return _make_error(
        label,
        start_pos,
        end_pos,
        norm_seg,
        f"Expected {length} digits, got '{norm_seg}'.",
        hint,
    )


def _validate_alpha_segment(label, norm_seg, start_pos, end_pos):
    if norm_seg.isascii() and norm_seg.isalpha():
        return None
    length = end_pos - start_pos + 1
    hint = _letter_lookalike_hint(norm_seg, start_pos)
    if not hint:
        hint = f"Use {length} uppercase English letters (A\u2013Z) only."
    return _make_error(
        label,
        start_pos,
        end_pos,
        norm_seg,
        f"Expected {length} letters, got '{norm_seg}'.",
        hint,
    )


def _empty_result(line_number, original, normalized):
    return {
        "line_number": line_number,
        "original": original,
        "normalized": normalized,
        "valid": False,
        "category": "unrecognised",
        "entity_type": "Not recognised",
        "listing_code": "",
        "listing_status": "N/A",
        "nic_code": "",
        "state_code": "",
        "state_name": "",
        "incorporation_year": "",
        "company_type_code": "",
        "company_type_name": "",
        "registration_number": "",
        "errors": [],
        "is_duplicate": False,
        "occurrence": 1,
        "total_occurrences": 1,
        "first_line": line_number,
    }


def _validate_cin(result, cleaned_raw, normalized, current_year):
    result["category"] = "company"
    result["entity_type"] = "Company"
    errors = []

    # Segment 1: Listing status (pos 1)
    listing_code = normalized[0:1]
    result["listing_code"] = listing_code
    if listing_code in LISTING_STATUS_CODES:
        result["listing_status"] = LISTING_STATUS_CODES[listing_code]
    else:
        result["listing_status"] = "Unknown"
        errors.append(
            _make_error(
                "Listing Status",
                1,
                1,
                listing_code,
                f"Must be 'L' (Listed) or 'U' (Unlisted), got '{listing_code}'.",
                "Use 'L' for listed companies or 'U' for unlisted companies.",
            )
        )

    # Segment 2: NIC industry code (pos 2–6)
    nic_raw = cleaned_raw[1:6]
    nic_code = normalized[1:6]
    result["nic_code"] = nic_code
    nic_error = _validate_digits_segment("NIC Industry Code", nic_raw, nic_code, 2, 6)
    if nic_error:
        errors.append(nic_error)

    # Segment 3: State / UT code (pos 7–8)
    state_code = normalized[6:8]
    result["state_code"] = state_code
    state_alpha_error = _validate_alpha_segment("State / UT Code", state_code, 7, 8)
    if state_alpha_error:
        errors.append(state_alpha_error)
    elif state_code in STATE_CODES:
        result["state_name"] = STATE_CODES[state_code]
    else:
        errors.append(
            _make_error(
                "State / UT Code",
                7,
                8,
                state_code,
                f"Unknown State / UT code '{state_code}'.",
                "Check the 2-letter MCA RoC state code (e.g., MH, DL, KA, TN, GJ, WB, TS, OD).",
            )
        )

    # Segment 4: Year of incorporation (pos 9–12)
    year_raw = cleaned_raw[8:12]
    year_code = normalized[8:12]
    result["incorporation_year"] = year_code
    year_digit_error = _validate_digits_segment("Year of Incorporation", year_raw, year_code, 9, 12)
    if year_digit_error:
        errors.append(year_digit_error)
    else:
        year_int = int(year_code)
        if year_int == 0:
            errors.append(
                _make_error(
                    "Year of Incorporation",
                    9,
                    12,
                    year_code,
                    "Year '0000' is not valid.",
                    f"Enter a 4-digit year between {MIN_INCORPORATION_YEAR} and {current_year}.",
                )
            )
        elif year_int < MIN_INCORPORATION_YEAR:
            errors.append(
                _make_error(
                    "Year of Incorporation",
                    9,
                    12,
                    year_code,
                    f"Year '{year_int}' is implausibly early (before {MIN_INCORPORATION_YEAR}).",
                    f"Verify the 4-digit incorporation year ({MIN_INCORPORATION_YEAR}\u2013{current_year}).",
                )
            )
        elif year_int > current_year:
            errors.append(
                _make_error(
                    "Year of Incorporation",
                    9,
                    12,
                    year_code,
                    f"Year '{year_int}' is in the future (current year is {current_year}).",
                    f"Check for a typo; year must not exceed {current_year}.",
                )
            )

    # Segment 5: Company Type / Class code (pos 13–15)
    type_code = normalized[12:15]
    result["company_type_code"] = type_code
    type_alpha_error = _validate_alpha_segment("Company Type Code", type_code, 13, 15)
    if type_alpha_error:
        errors.append(type_alpha_error)
    elif type_code in COMPANY_TYPE_CODES:
        result["company_type_name"] = COMPANY_TYPE_CODES[type_code]
    else:
        errors.append(
            _make_error(
                "Company Type Code",
                13,
                15,
                type_code,
                f"Unknown Company Type code '{type_code}'.",
                "Expected a valid MCA 3-letter class code such as PTC, PLC, OPC, NPL, GOI, SGC, FTC, ULL, or ULT.",
            )
        )

    # Segment 6: Registration number (pos 16–21)
    reg_raw = cleaned_raw[15:21]
    reg_code = normalized[15:21]
    result["registration_number"] = reg_code
    reg_error = _validate_digits_segment("Registration Number", reg_raw, reg_code, 16, 21)
    if reg_error:
        errors.append(reg_error)

    result["errors"] = errors
    result["valid"] = len(errors) == 0
    return result


def _validate_llpin(result, cleaned_raw, normalized):
    result["category"] = "llp"
    result["entity_type"] = "LLP"
    result["listing_status"] = "N/A"
    errors = []

    prefix = normalized[0:3]
    sep = normalized[3:4]
    suffix_raw = cleaned_raw[4:8]
    suffix = normalized[4:8]
    result["registration_number"] = suffix

    prefix_error = _validate_alpha_segment("LLPIN Prefix", prefix, 1, 3)
    if prefix_error:
        errors.append(prefix_error)

    if sep != "-":
        if sep in NON_STANDARD_DASHES:
            dash_name = NON_STANDARD_DASHES[sep]
            errors.append(
                _make_error(
                    "Separator",
                    4,
                    4,
                    sep,
                    f"Found {dash_name} instead of a standard ASCII hyphen '-'.",
                    f"Replace with a plain hyphen '-': '{prefix}-{suffix}'.",
                )
            )
        else:
            errors.append(
                _make_error(
                    "Separator",
                    4,
                    4,
                    sep,
                    f"Expected hyphen '-', got '{sep}'.",
                    f"LLPIN format is AAA-1234 (3 letters, hyphen, 4 digits). Did you mean '{prefix}-{suffix}'?",
                )
            )

    suffix_error = _validate_digits_segment("LLPIN Number", suffix_raw, suffix, 5, 8)
    if suffix_error:
        errors.append(suffix_error)

    result["errors"] = errors
    result["valid"] = len(errors) == 0
    return result


def _is_digit_or_lookalike(ch):
    return (ch.isascii() and ch.isdigit()) or ch in DIGIT_LOOKALIKES


def _looks_like_cin_21(cleaned_raw, normalized):
    """Return True if a 21-character string resembles a CIN (valid or malformed)."""
    if len(normalized) != CIN_LENGTH or not (normalized.isascii() and normalized.isalnum()):
        return False
    listing_ok = normalized[0] in ("L", "U")
    state_alpha = normalized[6:8].isalpha()
    type_alpha = normalized[12:15].isalpha()
    digit_hits = sum(
        1
        for pos in (*range(1, 6), *range(8, 12), *range(15, 21))
        if _is_digit_or_lookalike(cleaned_raw[pos])
    )
    if state_alpha and type_alpha and digit_hits >= 10:
        return True
    if listing_ok and digit_hits >= 9:
        return True
    return False


def _looks_like_cin_wrong_length(normalized):
    """Return True for alphanumeric L/U-prefixed near-miss CINs of wrong length."""
    length = len(normalized)
    if length == CIN_LENGTH or not (18 <= length <= 24):
        return False
    if not (normalized.isascii() and normalized.isalnum()):
        return False
    if normalized[0] not in ("L", "U"):
        return False
    real_digits = sum(1 for ch in normalized if ch.isdigit())
    return real_digits >= 8


def _looks_like_llpin_8(cleaned_raw, normalized):
    """Return True if an 8-char string has an LLPIN-like 3 + sep + 4 structure."""
    if len(normalized) != LLPIN_LENGTH:
        return False
    sep = normalized[3]
    if sep not in ("-", "_", " ", "/") and sep not in NON_STANDARD_DASHES:
        return False
    prefix = normalized[:3]
    suffix = cleaned_raw[4:]
    letter_hits = sum(1 for ch in prefix if ch.isascii() and ch.isalpha())
    suffix_hits = sum(1 for ch in suffix if _is_digit_or_lookalike(ch))
    return letter_hits >= 2 and suffix_hits >= 2


def _looks_like_llpin_missing_hyphen(cleaned_raw, normalized):
    if len(normalized) != 7:
        return False
    prefix = normalized[:3]
    suffix = cleaned_raw[3:]
    if not (prefix.isascii() and prefix.isalpha()):
        return False
    return all(_is_digit_or_lookalike(ch) for ch in suffix)


def _split_single_dash(text):
    """If text has exactly one ASCII or Unicode dash separator, return (left, sep, right)."""
    hits = [
        (idx, ch)
        for idx, ch in enumerate(text)
        if ch == "-" or ch in NON_STANDARD_DASHES
    ]
    if len(hits) != 1:
        return None
    idx, sep = hits[0]
    return text[:idx], sep, text[idx + 1 :]


def _looks_like_dash_separated_llpin(cleaned_raw, normalized):
    """Match strict LLPIN near-misses (e.g. AA-1234, AAA-123, AAA-12345).

    Rejects plain hyphenated words like HELLO-WORLD or arbitrary text.
    """
    parts = _split_single_dash(cleaned_raw)
    if parts is None:
        return False
    left_raw, _, right_raw = parts
    left = left_raw.upper()
    if not (2 <= len(left) <= 4 and 3 <= len(right_raw) <= 5):
        return False
    if not (left.isascii() and left.isalpha()):
        return False
    if not all(_is_digit_or_lookalike(ch) for ch in right_raw):
        return False
    real_digits = sum(1 for ch in right_raw if ch.isdigit())
    return real_digits >= 2


def validate_code(raw_line, line_number=1, current_year=None):
    """Validate a single CIN or LLPIN line and return a structured result dict."""
    if current_year is None:
        current_year = date.today().year

    original, cleaned_raw, normalized = clean_input(raw_line)
    result = _empty_result(line_number, original, normalized)
    length = len(normalized)

    # 1. Valid or clearly CIN-like 21-character Company code.
    if _looks_like_cin_21(cleaned_raw, normalized):
        return _validate_cin(result, cleaned_raw, normalized, current_year)

    # 2. Valid or clearly LLPIN-like 8-character LLP code.
    if _looks_like_llpin_8(cleaned_raw, normalized):
        return _validate_llpin(result, cleaned_raw, normalized)

    # 3. Foreign Company Registration Number (FCRN) pattern (e.g., F01234).
    if FCRN_REGEX.match(normalized):
        result["category"] = "fcrn"
        result["entity_type"] = "FCRN (Possible)"
        result["errors"].append(
            _make_error(
                "Format",
                1,
                length,
                normalized,
                f"Looks like a Foreign Company Registration Number (FCRN), not a CIN or LLPIN (length {length}).",
                "FCRNs start with 'F' followed by digits and are issued to foreign companies operating in India. This tool validates 21-char CINs and 8-char LLPINs only.",
            )
        )
        return result

    # 4. LLPIN missing hyphen (e.g., AAA1234 or AAO1234).
    if _looks_like_llpin_missing_hyphen(cleaned_raw, normalized):
        result["category"] = "llp"
        result["entity_type"] = "LLP"
        result["listing_status"] = "N/A"
        suggested_suffix = normalized[3:]
        result["errors"].append(
            _make_error(
                "Separator",
                4,
                4,
                "",
                "LLPIN is missing the hyphen between the 3-letter prefix and 4-digit suffix (length 7, expected 8).",
                f"Insert a hyphen '-': '{normalized[:3]}-{suggested_suffix}'.",
            )
        )
        suffix_error = _validate_digits_segment("LLPIN Number", cleaned_raw[3:], normalized[3:], 4, 7)
        if suffix_error:
            result["errors"].append(suffix_error)
        return result

    # 5. Strict dash-separated LLPIN near-miss (e.g., AA-1234, AAA-123, AAA-12345).
    if _looks_like_dash_separated_llpin(cleaned_raw, normalized):
        result["category"] = "llp"
        result["entity_type"] = "LLP"
        result["listing_status"] = "N/A"
        diff = length - LLPIN_LENGTH
        if diff == 0:
            left, _, right = _split_single_dash(normalized)
            result["errors"].append(
                _make_error(
                    "Format",
                    1,
                    length,
                    normalized,
                    f"LLPIN segments have wrong lengths: got {len(left)} letter(s) and {len(right)} digit(s); expected 3 letters and 4 digits.",
                    "Use format AAA-1234 (3 letters, standard hyphen '-', 4 digits).",
                )
            )
        else:
            diff_label = f"{abs(diff)} character{'s' if abs(diff) != 1 else ''} {'too long' if diff > 0 else 'short'}"
            result["errors"].append(
                _make_error(
                    "Length",
                    1,
                    length,
                    normalized,
                    f"Invalid LLPIN length: got {length} characters ({diff_label}); expected {LLPIN_LENGTH} (format: AAA-1234).",
                    "An LLPIN must have exactly 3 letters, a standard hyphen '-', and 4 digits.",
                )
            )
        return result

    # 6. Clearly CIN-like wrong length (e.g., 20-char or 22-char L/U-prefixed code).
    if _looks_like_cin_wrong_length(normalized):
        result["category"] = "company"
        result["entity_type"] = "Company"
        diff = length - CIN_LENGTH
        diff_label = f"{abs(diff)} character{'s' if abs(diff) != 1 else ''} {'too long' if diff > 0 else 'short'}"
        result["errors"].append(
            _make_error(
                "Length",
                1,
                length,
                normalized,
                f"Invalid CIN length: got {length} characters ({diff_label}); expected {CIN_LENGTH}.",
                (
                    f"Starts with '{normalized[0]}' like a CIN. Check for missing or extra digits. "
                    "A CIN must be exactly 21 characters: "
                    "[L/U][5-digit NIC][2-letter State][4-digit Year][3-letter Type][6-digit Reg No.]."
                ),
            )
        )
        return result

    # 7. Unrecognised (matches neither CIN, LLPIN, nor FCRN).
    result["category"] = "unrecognised"
    result["entity_type"] = "Not recognised"
    result["errors"].append(
        _make_error(
            "Format",
            1,
            length,
            normalized,
            f"Not recognised as a CIN, LLPIN, or FCRN (length {length} character{'s' if length != 1 else ''}).",
            "Expected a 21-char CIN (e.g., L17110MH1973PLC019786) or 8-char LLPIN (e.g., AAA-1234).",
        )
    )
    return result


def validate_bulk(raw_text, today=None):
    """Validate multiple newline-separated CIN/LLPIN lines.

    Raises ValueError if non-empty line count exceeds MAX_LINES.
    """
    current_year = (today or date.today()).year
    lines = raw_text.splitlines()

    skipped_blank_lines = 0
    non_empty = []
    for line_number, raw_line in enumerate(lines, start=1):
        _, _, normalized = clean_input(raw_line)
        if not normalized:
            skipped_blank_lines += 1
            continue
        non_empty.append((line_number, raw_line, normalized))

    if len(non_empty) > MAX_LINES:
        raise ValueError(
            f"Too many lines: received {len(non_empty)} non-empty lines. "
            f"Maximum allowed is {MAX_LINES} per request."
        )

    # First pass: track occurrence counts and first-seen line number for duplicates.
    counts_by_code = {}
    first_line_by_code = {}
    for line_number, _, normalized in non_empty:
        counts_by_code[normalized] = counts_by_code.get(normalized, 0) + 1
        first_line_by_code.setdefault(normalized, line_number)

    seen_so_far = {}
    results = []
    summary = {
        "total": 0,
        "valid": 0,
        "invalid": 0,
        "companies": {
            "total": 0,
            "valid": 0,
            "invalid": 0,
        },
        "llps": {
            "total": 0,
            "valid": 0,
            "invalid": 0,
        },
        "fcrn": 0,
        "unrecognised": 0,
        "duplicates": 0,
        "skipped_blank_lines": skipped_blank_lines,
    }

    for line_number, raw_line, normalized in non_empty:
        item = validate_code(raw_line, line_number=line_number, current_year=current_year)
        occurrence = seen_so_far.get(normalized, 0) + 1
        seen_so_far[normalized] = occurrence
        total_occurrences = counts_by_code[normalized]

        item["occurrence"] = occurrence
        item["total_occurrences"] = total_occurrences
        item["first_line"] = first_line_by_code[normalized]
        item["is_duplicate"] = occurrence > 1
        results.append(item)

        summary["total"] += 1
        if item["valid"]:
            summary["valid"] += 1
        else:
            summary["invalid"] += 1

        category = item["category"]
        if category == "company":
            summary["companies"]["total"] += 1
            if item["valid"]:
                summary["companies"]["valid"] += 1
            else:
                summary["companies"]["invalid"] += 1
        elif category == "llp":
            summary["llps"]["total"] += 1
            if item["valid"]:
                summary["llps"]["valid"] += 1
            else:
                summary["llps"]["invalid"] += 1
        elif category == "fcrn":
            summary["fcrn"] += 1
        else:
            summary["unrecognised"] += 1

        if item["is_duplicate"]:
            summary["duplicates"] += 1

    return {
        "summary": summary,
        "results": results,
        "current_year": current_year,
    }
