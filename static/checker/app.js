(function () {
  "use strict";

  // Format-valid, noise, duplicate, FCRN, and intentionally broken sample lines.
  // No fictional company names are used.
  var SAMPLE_INPUT = [
    "L17110MH1973PLC019786",
    '"U72900KA2015PTC082341",',
    "U74999DL2018OPC331204",
    "U85100TG2020NPL140512",
    "AAA-1234",
    "AAA-1234",
    "",
    "AAB\u20135678",
    "AAC1234",
    "L1711OMH1973PLC019786",
    "U72900XX2099ZZZ012345",
    "L17110MH1973PLC01978",
    "F01234",
    "U12345MH1820PTC000001",
    "L17l10MH1973PLC019786",
  ].join("\n");

  var form = document.getElementById("checker-form");
  var textarea = document.getElementById("codes-input");
  var liveLineCount = document.getElementById("live-line-count");
  var checkBtn = document.getElementById("check-btn");
  var sampleBtn = document.getElementById("sample-btn");
  var emptySampleBtn = document.getElementById("empty-sample-btn");
  var clearBtn = document.getElementById("clear-btn");
  var apiErrorBox = document.getElementById("api-error");

  var emptyState = document.getElementById("empty-state");
  var emptyTitle = document.getElementById("empty-title");
  var emptyBody = document.getElementById("empty-body");
  var resultsBody = document.getElementById("results-body");
  var tableWrap = document.getElementById("table-wrap");
  var resultsTbody = document.getElementById("results-tbody");
  var noMatches = document.getElementById("no-matches");

  var sumTotal = document.getElementById("sum-total");
  var sumValid = document.getElementById("sum-valid");
  var sumInvalid = document.getElementById("sum-invalid");
  var sumDuplicatesWrap = document.getElementById("sum-duplicates-wrap");
  var sumDuplicates = document.getElementById("sum-duplicates");
  var skippedNote = document.getElementById("skipped-note");
  var sumCoTotal = document.getElementById("sum-co-total");
  var sumCoValid = document.getElementById("sum-co-valid");
  var sumCoInvalid = document.getElementById("sum-co-invalid");
  var sumLlpTotal = document.getElementById("sum-llp-total");
  var sumLlpValid = document.getElementById("sum-llp-valid");
  var sumLlpInvalid = document.getElementById("sum-llp-invalid");
  var sumFcrn = document.getElementById("sum-fcrn");
  var outsideFcrnRow = document.getElementById("outside-fcrn-row");
  var sumUnrecognised = document.getElementById("sum-unrecognised");
  var outsideUnrecognisedRow = document.getElementById("outside-unrecognised-row");

  var filterButtons = Array.prototype.slice.call(document.querySelectorAll(".filter-btn"));
  var searchInput = document.getElementById("search-input");
  var exportCsvBtn = document.getElementById("export-csv-btn");

  var apiUrl = form.getAttribute("data-api-url");
  var maxLines = Number(form.getAttribute("data-max-lines")) || 5000;

  var state = {
    results: [],
    summary: null,
    filter: "all",
    search: "",
    expandedLines: new Set(),
  };

  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) {
      node.className = className;
    }
    if (text !== undefined && text !== null) {
      node.textContent = String(text);
    }
    return node;
  }

  function getCsrfToken() {
    var input = form.querySelector('[name="csrfmiddlewaretoken"]');
    if (input && input.value) {
      return input.value;
    }
    var match = document.cookie.match(/(?:^|;\s*)csrftoken=([^;]+)/);
    return match ? decodeURIComponent(match[1]) : "";
  }

  function countNonEmptyLines(text) {
    if (!text) {
      return 0;
    }
    var lines = text.split(/\r\n|\r|\n/);
    var count = 0;
    for (var i = 0; i < lines.length; i += 1) {
      var trimmed = lines[i].replace(/^[ \t]+|[ \t]+$/g, "");
      if (trimmed.length > 0) {
        count += 1;
      }
    }
    return count;
  }

  function updateLineCounter() {
    var count = countNonEmptyLines(textarea.value);
    var label = count === 1 ? "1 non-empty line" : count + " non-empty lines";
    if (count > maxLines) {
      label += " (exceeds " + maxLines + " limit)";
    }
    liveLineCount.textContent = label;
  }

  function showApiError(message) {
    apiErrorBox.textContent = message;
    apiErrorBox.hidden = false;
  }

  function hideApiError() {
    apiErrorBox.textContent = "";
    apiErrorBox.hidden = true;
  }

  function showEmptyState(titleText, bodyText) {
    emptyTitle.textContent = titleText;
    emptyBody.textContent = bodyText;
    emptyState.hidden = false;
    resultsBody.hidden = true;
  }

  function getFilteredResults() {
    var query = state.search.trim().toLowerCase();
    return state.results.filter(function (row) {
      if (state.filter === "valid" && !row.valid) {
        return false;
      }
      if (state.filter === "invalid" && row.valid) {
        return false;
      }
      if (state.filter === "company" && row.entity_type !== "Company") {
        return false;
      }
      if (state.filter === "llp" && row.entity_type !== "LLP") {
        return false;
      }
      if (!query) {
        return true;
      }
      var haystackParts = [
        row.original,
        row.normalized,
        row.valid ? "valid" : "invalid",
        row.entity_type,
        row.listing_status,
        row.nic_code,
        row.state_code,
        row.state_name,
        row.incorporation_year,
        row.company_type_code,
        row.company_type_name,
        row.registration_number,
        row.is_duplicate ? "duplicate" : "",
      ];
      if (row.errors && row.errors.length) {
        for (var i = 0; i < row.errors.length; i += 1) {
          haystackParts.push(row.errors[i].segment);
          haystackParts.push(row.errors[i].reason);
          haystackParts.push(row.errors[i].hint);
        }
      }
      return haystackParts.join(" ").toLowerCase().indexOf(query) !== -1;
    });
  }

  function buildSummaryText(row) {
    var container = document.createDocumentFragment();
    if (row.valid && row.entity_type === "Company") {
      var stateText = row.state_name
        ? row.state_name + " (" + row.state_code + ")"
        : row.state_code;
      var parts = [
        row.listing_status,
        stateText,
        row.incorporation_year,
        row.company_type_name || row.company_type_code,
      ];
      container.appendChild(el("p", "detail-line", parts.join(" \u00b7 ")));
      container.appendChild(
        el(
          "p",
          "detail-line detail-more",
          "NIC " + row.nic_code + " \u00b7 Reg. " + row.registration_number
        )
      );
      return container;
    }

    if (row.valid && row.entity_type === "LLP") {
      container.appendChild(
        el("p", "detail-line", "Listing: N/A \u00b7 Reg. " + row.registration_number)
      );
      return container;
    }

    if (row.errors && row.errors.length > 0) {
      var firstErr = row.errors[0];
      container.appendChild(
        el(
          "p",
          "detail-line detail-error-primary",
          firstErr.segment + " (pos " + firstErr.position + "): " + firstErr.reason
        )
      );
      if (firstErr.hint) {
        container.appendChild(el("p", "detail-line detail-hint", firstErr.hint));
      }
      if (row.errors.length > 1) {
        var extraCount = row.errors.length - 1;
        container.appendChild(
          el(
            "p",
            "detail-line detail-more",
            "+" + extraCount + " more issue" + (extraCount === 1 ? "" : "s") + " \u2014 open Details."
          )
        );
      }
    }
    return container;
  }

  function appendBreakdownItem(grid, label, value, sub) {
    var item = el("div", "breakdown-item");
    item.appendChild(el("span", "breakdown-label", label));
    item.appendChild(el("span", "breakdown-value", value || "\u2014"));
    if (sub) {
      item.appendChild(el("span", "breakdown-sub", sub));
    }
    grid.appendChild(item);
  }

  function buildDetailRow(row) {
    var tr = el("tr", "detail-row");
    var td = el("td");
    td.colSpan = 6;

    if (row.entity_type === "Company" && row.normalized.length === 21) {
      var cinGrid = el("div", "breakdown-grid");
      appendBreakdownItem(cinGrid, "Listing (pos 1)", row.listing_code, row.listing_status);
      appendBreakdownItem(cinGrid, "NIC Code (pos 2\u20136)", row.nic_code, "Industry code");
      appendBreakdownItem(cinGrid, "State / UT (pos 7\u20138)", row.state_code, row.state_name || "Unknown code");
      appendBreakdownItem(cinGrid, "Year (pos 9\u201312)", row.incorporation_year, "Incorporation year");
      appendBreakdownItem(
        cinGrid,
        "Company Type (pos 13\u201315)",
        row.company_type_code,
        row.company_type_name || "Unknown code"
      );
      appendBreakdownItem(cinGrid, "Reg. No. (pos 16\u201321)", row.registration_number, "6-digit sequence");
      td.appendChild(cinGrid);
    } else if (row.entity_type === "LLP" && row.normalized.length === 8) {
      var llpGrid = el("div", "breakdown-grid");
      appendBreakdownItem(llpGrid, "Prefix (pos 1\u20133)", row.normalized.slice(0, 3), "3 uppercase letters");
      appendBreakdownItem(llpGrid, "Separator (pos 4)", row.normalized.slice(3, 4), "ASCII hyphen '-'");
      appendBreakdownItem(llpGrid, "Number (pos 5\u20138)", row.normalized.slice(4, 8), "4-digit sequence");
      appendBreakdownItem(llpGrid, "Listing Status", "N/A", "LLPs are unlisted entities");
      td.appendChild(llpGrid);
    }

    if (row.errors && row.errors.length > 0) {
      var list = el("ul", "error-list");
      for (var i = 0; i < row.errors.length; i += 1) {
        var err = row.errors[i];
        var li = el("li");
        li.appendChild(el("span", "error-meta", err.segment));
        li.appendChild(el("span", "error-pos", "[pos " + err.position + "]"));
        li.appendChild(el("span", "error-reason", err.reason));
        if (err.hint) {
          li.appendChild(el("span", "error-hint-text", "Hint: " + err.hint));
        }
        list.appendChild(li);
      }
      td.appendChild(list);
    }

    tr.appendChild(td);
    return tr;
  }

  function setCountCell(node, value) {
    node.textContent = String(value);
    node.classList.toggle("num-zero", value === 0);
  }

  function renderSummary() {
    var s = state.summary;
    if (!s) {
      return;
    }
    var companies = s.companies || { total: 0, valid: 0, invalid: 0 };
    var llps = s.llps || { total: 0, valid: 0, invalid: 0 };
    var fcrnCount = s.fcrn || 0;
    var unrecognisedCount = s.unrecognised || 0;
    var skipped = s.skipped_blank_lines || 0;

    sumTotal.textContent = String(s.total);
    sumValid.textContent = String(s.valid);
    sumInvalid.textContent = String(s.invalid);

    sumDuplicates.textContent = String(s.duplicates);
    sumDuplicatesWrap.classList.toggle("has-duplicates", s.duplicates > 0);
    skippedNote.textContent =
      skipped + " blank line" + (skipped === 1 ? "" : "s") + " skipped";

    setCountCell(sumCoTotal, companies.total);
    setCountCell(sumCoValid, companies.valid);
    setCountCell(sumCoInvalid, companies.invalid);

    setCountCell(sumLlpTotal, llps.total);
    setCountCell(sumLlpValid, llps.valid);
    setCountCell(sumLlpInvalid, llps.invalid);

    sumFcrn.textContent = String(fcrnCount);
    outsideFcrnRow.classList.toggle("is-zero", fcrnCount === 0);

    sumUnrecognised.textContent = String(unrecognisedCount);
    outsideUnrecognisedRow.classList.toggle("is-zero", unrecognisedCount === 0);
  }

  function renderTable() {
    var rows = getFilteredResults();

    while (resultsTbody.firstChild) {
      resultsTbody.removeChild(resultsTbody.firstChild);
    }

    var exportLabel =
      state.filter === "all" && !state.search.trim()
        ? "Export CSV"
        : "Export CSV (" + rows.length + ")";
    exportCsvBtn.textContent = exportLabel;
    exportCsvBtn.disabled = rows.length === 0;

    if (rows.length === 0) {
      tableWrap.hidden = true;
      noMatches.hidden = false;
      return;
    }

    tableWrap.hidden = false;
    noMatches.hidden = true;

    for (var i = 0; i < rows.length; i += 1) {
      (function (row) {
        var tr = el("tr", "result-row");

        var tdLine = el("td", "col-line");
        tdLine.appendChild(el("span", "line-num", row.line_number));
        tr.appendChild(tdLine);

        var tdCode = el("td", "col-code");
        tdCode.appendChild(el("span", "code-value", row.normalized));
        if (row.original !== row.normalized) {
          tdCode.appendChild(el("span", "code-original", "raw: " + row.original));
        }
        if (row.is_duplicate) {
          tdCode.appendChild(
            el(
              "span",
              "dup-flag",
              "Duplicate of line " + row.first_line + " (" + row.occurrence + "/" + row.total_occurrences + ")"
            )
          );
        } else if (row.total_occurrences > 1) {
          tdCode.appendChild(
            el("span", "first-dup-note", "Appears " + row.total_occurrences + "\u00d7 in batch")
          );
        }
        tr.appendChild(tdCode);

        var tdStatus = el("td", "col-status");
        tdStatus.appendChild(
          el(
            "span",
            row.valid ? "status-tag status-valid" : "status-tag status-invalid",
            row.valid ? "Valid" : "Invalid"
          )
        );
        tr.appendChild(tdStatus);

        var tdEntity = el("td", "col-entity");
        tdEntity.appendChild(el("span", "entity-text", row.entity_type));
        tr.appendChild(tdEntity);

        var tdDetails = el("td", "col-details");
        tdDetails.appendChild(buildSummaryText(row));
        tr.appendChild(tdDetails);

        var tdAction = el("td", "col-action");
        var isExpanded = state.expandedLines.has(row.line_number);
        var toggleBtn = el("button", "toggle-btn", isExpanded ? "Hide" : "Details");
        toggleBtn.type = "button";
        toggleBtn.setAttribute("aria-expanded", isExpanded ? "true" : "false");
        toggleBtn.addEventListener("click", function () {
          if (state.expandedLines.has(row.line_number)) {
            state.expandedLines.delete(row.line_number);
          } else {
            state.expandedLines.add(row.line_number);
          }
          renderTable();
        });
        tdAction.appendChild(toggleBtn);
        tr.appendChild(tdAction);

        resultsTbody.appendChild(tr);

        if (isExpanded) {
          resultsTbody.appendChild(buildDetailRow(row));
        }
      })(rows[i]);
    }
  }

  function csvSafeCell(value) {
    var text = value === undefined || value === null ? "" : String(value);
    // Neutralize spreadsheet formula injection (=, +, -, @, tab, CR).
    if (/^[=+\-@\t\r]/.test(text) || /^[ \t]*[=+\-@]/.test(text)) {
      text = "'" + text;
    }
    if (/[",\r\n]/.test(text)) {
      text = '"' + text.replace(/"/g, '""') + '"';
    }
    return text;
  }

  function exportCsv() {
    var rows = getFilteredResults();
    if (!rows.length) {
      return;
    }

    var headers = [
      "Line",
      "Original Input",
      "Normalized Code",
      "Status",
      "Entity Type",
      "Listing Status",
      "NIC Code",
      "State Code",
      "State Name",
      "Year of Incorporation",
      "Company Type Code",
      "Company Type",
      "Registration Number",
      "Duplicate",
      "First Line",
      "Occurrence",
      "Total Occurrences",
      "Validation Details",
    ];

    var lines = [headers.map(csvSafeCell).join(",")];
    for (var i = 0; i < rows.length; i += 1) {
      var r = rows[i];
      var details = "";
      if (r.errors && r.errors.length) {
        details = r.errors
          .map(function (e) {
            return e.segment + " [pos " + e.position + "]: " + e.reason + (e.hint ? " (" + e.hint + ")" : "");
          })
          .join(" | ");
      }
      var cells = [
        r.line_number,
        r.original,
        r.normalized,
        r.valid ? "Valid" : "Invalid",
        r.entity_type,
        r.listing_status,
        r.nic_code,
        r.state_code,
        r.state_name,
        r.incorporation_year,
        r.company_type_code,
        r.company_type_name,
        r.registration_number,
        r.is_duplicate ? "Yes" : "No",
        r.first_line,
        r.occurrence,
        r.total_occurrences,
        details,
      ];
      lines.push(cells.map(csvSafeCell).join(","));
    }

    var csvContent = lines.join("\r\n");
    var blob = new Blob([csvContent], { type: "text/csv;charset=utf-8;" });
    var url = URL.createObjectURL(blob);
    var link = document.createElement("a");
    link.href = url;
    link.download = "cin-llpin-check-results.csv";
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
  }

  function submitCodes() {
    hideApiError();
    var text = textarea.value;
    checkBtn.disabled = true;
    checkBtn.textContent = "Checking\u2026";

    fetch(apiUrl, {
      method: "POST",
      credentials: "same-origin",
      headers: {
        "Content-Type": "application/json",
        "X-CSRFToken": getCsrfToken(),
      },
      body: JSON.stringify({ input: text }),
    })
      .then(function (response) {
        return response
          .json()
          .catch(function () {
            return null;
          })
          .then(function (payload) {
            return { ok: response.ok, status: response.status, payload: payload };
          });
      })
      .then(function (res) {
        if (!res.ok) {
          var message =
            res.payload && res.payload.error
              ? res.payload.error
              : "Request failed (HTTP " + res.status + "). Please try again.";
          showApiError(message);
          return;
        }

        state.summary = res.payload.summary;
        state.results = res.payload.results || [];
        state.expandedLines = new Set();

        if (state.results.length === 0) {
          var skipped = state.summary ? state.summary.skipped_blank_lines : 0;
          var bodyMsg =
            skipped > 0
              ? "Skipped " +
                skipped +
                " blank or whitespace-only line" +
                (skipped === 1 ? "" : "s") +
                ". Paste one or more CINs or LLPINs above, or load the sample batch."
              : "Paste one or more CINs or LLPINs above and select Check codes, or load the sample batch.";
          showEmptyState("No codes found to validate.", bodyMsg);
          return;
        }

        emptyState.hidden = true;
        resultsBody.hidden = false;
        renderSummary();
        renderTable();
      })
      .catch(function () {
        showApiError("Network error while contacting the validator. Please check that the server is running.");
      })
      .finally(function () {
        checkBtn.disabled = false;
        checkBtn.textContent = "Check codes";
      });
  }

  function loadSample() {
    textarea.value = SAMPLE_INPUT;
    updateLineCounter();
    hideApiError();
    submitCodes();
  }

  function clearAll() {
    textarea.value = "";
    searchInput.value = "";
    state.search = "";
    state.filter = "all";
    state.results = [];
    state.summary = null;
    state.expandedLines = new Set();
    for (var i = 0; i < filterButtons.length; i += 1) {
      var isAll = filterButtons[i].getAttribute("data-filter") === "all";
      filterButtons[i].classList.toggle("is-active", isAll);
      filterButtons[i].setAttribute("aria-selected", isAll ? "true" : "false");
    }
    hideApiError();
    updateLineCounter();
    showEmptyState(
      "No codes checked yet.",
      "Paste one or more CINs or LLPINs above and select Check codes, or try a sample batch covering valid formats, Excel noise, duplicates, FCRNs, and common typos."
    );
    textarea.focus();
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    submitCodes();
  });

  textarea.addEventListener("input", updateLineCounter);
  sampleBtn.addEventListener("click", loadSample);
  emptySampleBtn.addEventListener("click", loadSample);
  clearBtn.addEventListener("click", clearAll);
  exportCsvBtn.addEventListener("click", exportCsv);

  searchInput.addEventListener("input", function () {
    state.search = searchInput.value;
    renderTable();
  });

  for (var i = 0; i < filterButtons.length; i += 1) {
    (function (btn) {
      btn.addEventListener("click", function () {
        state.filter = btn.getAttribute("data-filter");
        for (var j = 0; j < filterButtons.length; j += 1) {
          var active = filterButtons[j] === btn;
          filterButtons[j].classList.toggle("is-active", active);
          filterButtons[j].setAttribute("aria-selected", active ? "true" : "false");
        }
        renderTable();
      });
    })(filterButtons[i]);
  }

  updateLineCounter();
})();
