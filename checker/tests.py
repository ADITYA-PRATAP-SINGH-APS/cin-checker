"""Tests for pure parser logic and JSON API endpoints (no DB required)."""

import json
from datetime import date

from django.test import SimpleTestCase
from django.urls import reverse

from .constants import MAX_LINES
from .parser import clean_input, validate_bulk, validate_code


class ParserUnitTests(SimpleTestCase):
    TODAY = date(2026, 6, 15)

    def test_valid_listed_cin(self):
        res = validate_code("L17110MH1973PLC019786", current_year=self.TODAY.year)
        self.assertTrue(res["valid"])
        self.assertEqual(res["entity_type"], "Company")
        self.assertEqual(res["listing_code"], "L")
        self.assertEqual(res["listing_status"], "Listed")
        self.assertEqual(res["nic_code"], "17110")
        self.assertEqual(res["state_code"], "MH")
        self.assertEqual(res["state_name"], "Maharashtra")
        self.assertEqual(res["incorporation_year"], "1973")
        self.assertEqual(res["company_type_code"], "PLC")
        self.assertEqual(res["company_type_name"], "Public Limited Company")
        self.assertEqual(res["registration_number"], "019786")
        self.assertEqual(res["errors"], [])

    def test_valid_unlisted_company_types(self):
        cases = [
            ("U72900KA2015PTC082341", "PTC", "Private Limited Company", "Karnataka"),
            ("U74999DL2018OPC331204", "OPC", "One Person Company", "Delhi"),
            ("U85100TG2020NPL140512", "NPL", "Not-for-Profit Company (Section 8)", "Telangana"),
            ("U40100TS2022GOI012345", "GOI", "Government of India (Central Govt.) Company", "Telangana"),
            ("U40100OD2021SGC012345", "SGC", "State Government Company", "Odisha"),
            ("U72200OR2005FTC012345", "FTC", "Subsidiary of Foreign Company (Private)", "Odisha"),
            ("U65999GJ1995FLC012345", "FLC", "Financial Lease Company (Public)", "Gujarat"),
            ("U99999WB1980ULL012345", "ULL", "Public Company with Unlimited Liability", "West Bengal"),
            ("U99999TN1990ULT012345", "ULT", "Private Company with Unlimited Liability", "Tamil Nadu"),
        ]
        for code, expected_type, expected_name, expected_state in cases:
            with self.subTest(code=code):
                res = validate_code(code, current_year=self.TODAY.year)
                self.assertTrue(res["valid"], res["errors"])
                self.assertEqual(res["listing_status"], "Unlisted")
                self.assertEqual(res["company_type_code"], expected_type)
                self.assertEqual(res["company_type_name"], expected_name)
                self.assertEqual(res["state_name"], expected_state)

    def test_valid_llpin(self):
        res = validate_code("AAA-1234", current_year=self.TODAY.year)
        self.assertTrue(res["valid"])
        self.assertEqual(res["entity_type"], "LLP")
        self.assertEqual(res["listing_status"], "N/A")
        self.assertEqual(res["registration_number"], "1234")
        self.assertEqual(res["errors"], [])

    def test_input_noise_cleanup(self):
        raw = '  "u72900ka2015ptc082341", \t'
        original, cleaned_raw, normalized = clean_input(raw)
        self.assertEqual(original, raw)
        self.assertEqual(cleaned_raw, "u72900ka2015ptc082341")
        self.assertEqual(normalized, "U72900KA2015PTC082341")

        res = validate_code(raw, current_year=self.TODAY.year)
        self.assertTrue(res["valid"])
        self.assertEqual(res["original"], raw)
        self.assertEqual(res["normalized"], "U72900KA2015PTC082341")

    def test_invalid_listing_status(self):
        res = validate_code("X17110MH1973PLC019786", current_year=self.TODAY.year)
        self.assertFalse(res["valid"])
        self.assertEqual(res["errors"][0]["segment"], "Listing Status")
        self.assertEqual(res["errors"][0]["position"], "1")

    def test_digit_lookalike_hints_O_I_and_lowercase_l(self):
        res_o = validate_code("L1711OMH1973PLC019786", current_year=self.TODAY.year)
        self.assertFalse(res_o["valid"])
        self.assertEqual(res_o["errors"][0]["segment"], "NIC Industry Code")
        self.assertIn("O", res_o["errors"][0]["hint"])
        self.assertIn("17110", res_o["errors"][0]["hint"])

        res_i = validate_code("L17110MH1973PLCO1I786", current_year=self.TODAY.year)
        self.assertFalse(res_i["valid"])
        self.assertEqual(res_i["errors"][0]["segment"], "Registration Number")
        self.assertIn("O", res_i["errors"][0]["hint"])
        self.assertIn("I", res_i["errors"][0]["hint"])
        self.assertIn("011786", res_i["errors"][0]["hint"])

        res_l = validate_code("L17l10MH1973PLC019786", current_year=self.TODAY.year)
        self.assertFalse(res_l["valid"])
        self.assertEqual(res_l["errors"][0]["segment"], "NIC Industry Code")
        self.assertIn("lowercase 'l'", res_l["errors"][0]["hint"])
        self.assertIn("17110", res_l["errors"][0]["hint"])

    def test_year_validation_zero_early_and_future(self):
        for bad_year, expected_phrase in [
            ("0000", "0000"),
            ("1849", "implausibly early"),
            ("2099", "future"),
        ]:
            with self.subTest(year=bad_year):
                code = f"U72900MH{bad_year}PTC012345"
                res = validate_code(code, current_year=self.TODAY.year)
                self.assertFalse(res["valid"])
                self.assertEqual(res["errors"][0]["segment"], "Year of Incorporation")
                self.assertIn(expected_phrase, res["errors"][0]["reason"])

        # Boundary years 1850 and current_year must pass.
        self.assertTrue(validate_code("U72900MH1850PTC012345", current_year=self.TODAY.year)["valid"])
        self.assertTrue(
            validate_code(f"U72900MH{self.TODAY.year}PTC012345", current_year=self.TODAY.year)["valid"]
        )

    def test_unknown_state_and_company_type_codes(self):
        res = validate_code("U72900XX2020ZZZ012345", current_year=self.TODAY.year)
        self.assertFalse(res["valid"])
        segments = {e["segment"]: e for e in res["errors"]}
        self.assertIn("State / UT Code", segments)
        self.assertIn("XX", segments["State / UT Code"]["reason"])
        self.assertIn("Company Type Code", segments)
        self.assertIn("ZZZ", segments["Company Type Code"]["reason"])

    def test_llpin_missing_hyphen_and_unicode_dashes(self):
        res_missing = validate_code("AAA1234", current_year=self.TODAY.year)
        self.assertFalse(res_missing["valid"])
        self.assertEqual(res_missing["entity_type"], "LLP")
        self.assertIn("missing the hyphen", res_missing["errors"][0]["reason"])
        self.assertIn("AAA-1234", res_missing["errors"][0]["hint"])

        res_endash = validate_code("AAA\u20131234", current_year=self.TODAY.year)
        self.assertFalse(res_endash["valid"])
        self.assertEqual(res_endash["errors"][0]["segment"], "Separator")
        self.assertIn("en-dash", res_endash["errors"][0]["reason"])

        res_emdash = validate_code("AAA\u20141234", current_year=self.TODAY.year)
        self.assertFalse(res_emdash["valid"])
        self.assertIn("em-dash", res_emdash["errors"][0]["reason"])

    def test_llpin_bad_prefix_and_lookalike_suffix(self):
        res = validate_code("A0A-12O4", current_year=self.TODAY.year)
        self.assertFalse(res["valid"])
        segments = {e["segment"]: e for e in res["errors"]}
        self.assertIn("LLPIN Prefix", segments)
        self.assertIn("LLPIN Number", segments)
        self.assertIn("1204", segments["LLPIN Number"]["hint"])

    def test_wrong_length_messages(self):
        res_20 = validate_code("L17110MH1973PLC01978", current_year=self.TODAY.year)
        self.assertFalse(res_20["valid"])
        self.assertIn("20 characters", res_20["errors"][0]["reason"])

        res_22 = validate_code("L17110MH1973PLC0197860", current_year=self.TODAY.year)
        self.assertFalse(res_22["valid"])
        self.assertIn("22 characters", res_22["errors"][0]["reason"])

        res_short = validate_code("ABC", current_year=self.TODAY.year)
        self.assertFalse(res_short["valid"])
        self.assertIn("3 characters", res_short["errors"][0]["reason"])

        res_llp_long = validate_code("AAA-12345", current_year=self.TODAY.year)
        self.assertFalse(res_llp_long["valid"])
        self.assertIn("9 characters", res_llp_long["errors"][0]["reason"])

    def test_fcrn_detection(self):
        res = validate_code("F01234", current_year=self.TODAY.year)
        self.assertFalse(res["valid"])
        self.assertEqual(res["category"], "fcrn")
        self.assertEqual(res["entity_type"], "FCRN (Possible)")
        self.assertIn("FCRN", res["errors"][0]["reason"])

    def test_non_entity_junk_classified_as_unrecognised(self):
        for raw in [
            "HELLO-WORLD",
            "<script>alert(1)</script>",
            "=1+1",
            "FOO-BAR",
            "123-4567",
            "XXXXXXXXXXXXXXXXXXXXX",
            "123456789012345678901",
            "RANDOMLONGTEXTSTRINGHERE",
        ]:
            with self.subTest(raw=raw):
                res = validate_code(raw, current_year=self.TODAY.year)
                self.assertFalse(res["valid"])
                self.assertEqual(res["category"], "unrecognised")
                self.assertEqual(res["entity_type"], "Not recognised")

    def test_summary_reconciliation_invariants(self):
        text = "\n".join([
            "L17110MH1973PLC019786",       # company valid
            "U72900KA2015PTC082341",       # company valid
            "L1711OMH1973PLC019786",       # company invalid (O vs 0)
            "L17110MH1973PLC01978",        # company invalid (len 20)
            "X17110MH1973PLC019786",       # company invalid (bad listing char)
            "AAA-1234",                    # llp valid
            "AAA-1234",                    # llp valid (dup)
            "AAA1234",                     # llp invalid (missing hyphen)
            "AAB\u20135678",               # llp invalid (en-dash)
            "AA-1234",                     # llp invalid (wrong length)
            "AAA-12345",                   # llp invalid (wrong length)
            "F01234",                      # fcrn
            "HELLO-WORLD",                 # unrecognised
            "<script>alert(1)</script>",   # unrecognised
            "=1+1",                        # unrecognised
            "",                            # blank
            "   ",                         # blank
        ])
        data = validate_bulk(text, today=self.TODAY)
        s = data["summary"]

        self.assertEqual(s["companies"], {"total": 5, "valid": 2, "invalid": 3})
        self.assertEqual(s["llps"], {"total": 6, "valid": 2, "invalid": 4})
        self.assertEqual(s["fcrn"], 1)
        self.assertEqual(s["unrecognised"], 3)
        self.assertEqual(s["duplicates"], 1)
        self.assertEqual(s["skipped_blank_lines"], 2)

        # Strict mutual-exclusivity and reconciliation invariants.
        self.assertEqual(s["companies"]["total"], s["companies"]["valid"] + s["companies"]["invalid"])
        self.assertEqual(s["llps"]["total"], s["llps"]["valid"] + s["llps"]["invalid"])
        self.assertEqual(s["valid"], s["companies"]["valid"] + s["llps"]["valid"])
        self.assertEqual(
            s["invalid"],
            s["companies"]["invalid"] + s["llps"]["invalid"] + s["fcrn"] + s["unrecognised"],
        )
        self.assertEqual(s["total"], s["valid"] + s["invalid"])
        self.assertEqual(
            s["total"],
            s["companies"]["total"] + s["llps"]["total"] + s["fcrn"] + s["unrecognised"],
        )

    def test_duplicates_and_blank_lines(self):
        text = "\n  \nL17110MH1973PLC019786\n\nAAA-1234\n  \"aaa-1234\",\n"
        data = validate_bulk(text, today=self.TODAY)
        self.assertEqual(data["summary"]["total"], 3)
        self.assertEqual(data["summary"]["valid"], 3)
        self.assertEqual(data["summary"]["invalid"], 0)
        self.assertEqual(data["summary"]["companies"], {"total": 1, "valid": 1, "invalid": 0})
        self.assertEqual(data["summary"]["llps"], {"total": 2, "valid": 2, "invalid": 0})
        self.assertEqual(data["summary"]["fcrn"], 0)
        self.assertEqual(data["summary"]["unrecognised"], 0)
        self.assertEqual(data["summary"]["duplicates"], 1)
        self.assertEqual(data["summary"]["skipped_blank_lines"], 3)

        first_llp = data["results"][1]
        second_llp = data["results"][2]
        self.assertFalse(first_llp["is_duplicate"])
        self.assertEqual(first_llp["total_occurrences"], 2)
        self.assertTrue(second_llp["is_duplicate"])
        self.assertEqual(second_llp["first_line"], 5)
        self.assertEqual(second_llp["occurrence"], 2)

    def test_empty_and_whitespace_only(self):
        data = validate_bulk("   \n\t\n  ", today=self.TODAY)
        self.assertEqual(data["summary"]["total"], 0)
        self.assertEqual(data["summary"]["skipped_blank_lines"], 3)
        self.assertEqual(data["results"], [])

    def test_over_max_lines_raises_value_error(self):
        too_many = "\n".join(["AAA-1234"] * (MAX_LINES + 1))
        with self.assertRaises(ValueError):
            validate_bulk(too_many, today=self.TODAY)


class CheckerApiTests(SimpleTestCase):
    def test_index_renders_successfully(self):
        response = self.client.get(reverse("checker:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "CIN")
        self.assertContains(response, "LLPIN")
        self.assertContains(response, "csrfmiddlewaretoken")

    def test_api_valid_post(self):
        payload = json.dumps({"input": "L17110MH1973PLC019786\nAAA-1234\nF01234\nHELLO-WORLD\n"})
        response = self.client.post(
            reverse("checker:check_bulk_api"),
            data=payload,
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 200)
        body = response.json()
        s = body["summary"]
        self.assertEqual(s["total"], 4)
        self.assertEqual(s["valid"], 2)
        self.assertEqual(s["invalid"], 2)
        self.assertEqual(s["companies"], {"total": 1, "valid": 1, "invalid": 0})
        self.assertEqual(s["llps"], {"total": 1, "valid": 1, "invalid": 0})
        self.assertEqual(s["fcrn"], 1)
        self.assertEqual(s["unrecognised"], 1)

    def test_api_empty_input(self):
        response = self.client.post(
            reverse("checker:check_bulk_api"),
            data=json.dumps({"input": "  \n  "}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["summary"]["total"], 0)
        self.assertEqual(response.json()["summary"]["skipped_blank_lines"], 2)

    def test_api_over_limit_returns_400_json(self):
        too_many = "\n".join(["AAA-1234"] * (MAX_LINES + 1))
        response = self.client.post(
            reverse("checker:check_bulk_api"),
            data=json.dumps({"input": too_many}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("5000", response.json()["error"])

    def test_api_malformed_json_returns_400_json(self):
        response = self.client.post(
            reverse("checker:check_bulk_api"),
            data="{bad json",
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response["Content-Type"], "application/json")
        self.assertIn("Malformed JSON", response.json()["error"])

    def test_api_wrong_json_shape_returns_400_json(self):
        response = self.client.post(
            reverse("checker:check_bulk_api"),
            data=json.dumps({"input": 123}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

    def test_api_non_post_returns_405_json(self):
        response = self.client.get(reverse("checker:check_bulk_api"))
        self.assertEqual(response.status_code, 405)
        self.assertEqual(response["Content-Type"], "application/json")
        self.assertEqual(response["Allow"], "POST")
        self.assertIn("error", response.json())
