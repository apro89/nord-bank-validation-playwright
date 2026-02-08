"""
Pytest configuration and shared fixtures.
Uses pytest-playwright for browser/page fixtures (auto-loaded) and adds project-specific ones.
"""

import atexit
import os
import subprocess
import sys
from pathlib import Path

import pytest
from slugify import slugify

from config.settings import SETTINGS
from pages.login_page import LoginPage

# Set in pytest_configure from --output (pytest-playwright option)
_artifacts_output_dir = "test-results"


def _open_report_in_browser(path: str) -> None:
    """Open HTML file in the default browser (macOS, Windows, Linux)."""
    path = os.path.abspath(path)
    if not os.path.exists(path):
        return
    try:
        if sys.platform == "darwin":
            subprocess.run(["open", path], check=False)
        elif sys.platform == "win32":
            os.startfile(path)
        else:
            subprocess.run(["xdg-open", path], check=False)
    except Exception:
        pass


def pytest_configure(config):
    """Remember artifacts dir; register opening HTML report in browser at exit."""
    global _artifacts_output_dir
    try:
        _artifacts_output_dir = config.getoption("--output", default="test-results")
    except ValueError:
        pass  # --output not registered (e.g. pytest-playwright not loaded)

    htmlpath = getattr(config.option, "htmlpath", None)
    if htmlpath:
        atexit.register(_rewrite_report_with_grouped_tables, htmlpath)
        atexit.register(_open_report_in_browser, htmlpath)


def _rewrite_report_with_grouped_tables(htmlpath: str) -> None:
    """Inject script into report.html that groups rows by (file, class) and renders nested tables."""
    path = Path(htmlpath).resolve()
    if not path.exists():
        return
    try:
        html = path.read_text(encoding="utf-8")
    except Exception:
        return
    # Script: wait for table to be populated by pytest-html, then replace with group rows + nested tables
    script = r"""
<script>
(function() {
  function runGroupedReport() {
    var container = document.getElementById('data-container');
    if (!container || !container.getAttribute('data-jsonblob')) return;
    var data;
    try {
      data = JSON.parse(container.getAttribute('data-jsonblob'));
    } catch (e) { return; }
    var testsObj = data.tests || {};
    var nodeids = Object.keys(testsObj);
    if (nodeids.length === 0) return;
    var table = document.getElementById('results-table');
    if (!table) return;
    var tbodies = table.querySelectorAll('tbody');
    if (tbodies.length === 0) return;
    function getFileAndClass(nodeid) {
      var parts = nodeid.split('::');
      var filePart = parts[0] || '';
      var file = filePart.split('/').pop() || filePart;
      var cls = parts[1] || '';
      return { file: file, class: cls };
    }
    function getClassDocFromTestId(html) {
      if (!html) return '';
      var m = html.match(new RegExp('data-test-class-doc="([^"]*)"'));
      if (m) return m[1].replace(new RegExp('&amp;', 'g'), '&').replace(new RegExp('&lt;', 'g'), '<').replace(new RegExp('&gt;', 'g'), '>').replace(new RegExp('&quot;', 'g'), '"');
      var m2 = html.match(new RegExp('<strong>([^<]*)<\\/strong>'));
      return m2 ? m2[1] : '';
    }
    var groups = [];
    var current = null;
    for (var i = 0; i < nodeids.length; i++) {
      var n = nodeids[i];
      var t = testsObj[n][0];
      var fc = getFileAndClass(n);
      var classDoc = getClassDocFromTestId(t.testId);
      if (!current || current.file !== fc.file || current.class !== fc.class) {
        current = { file: fc.file, class: fc.class, classDoc: classDoc || (current ? current.classDoc : ''), tests: [] };
        groups.push(current);
      }
      current.tests.push({ nodeid: n, test: t });
      if (classDoc) current.classDoc = classDoc;
    }
    for (var j = 0; j < tbodies.length; j++) tbodies[j].remove();
    var fragment = document.createDocumentFragment();
    for (var g = 0; g < groups.length; g++) {
      var gr = groups[g];
      var title = gr.file + (gr.classDoc ? ' — ' + gr.classDoc : '');
      var tr = document.createElement('tr');
      tr.className = 'group-row';
      var td = document.createElement('td');
      td.colSpan = 5;
      td.style.verticalAlign = 'top';
      td.style.padding = '0.75em';
      td.style.backgroundColor = '#f8f9fa';
      var titleDiv = document.createElement('div');
      titleDiv.style.fontWeight = 'bold';
      titleDiv.style.marginBottom = '0.5em';
      titleDiv.style.fontSize = '1.05em';
      titleDiv.textContent = title;
      var nested = document.createElement('table');
      nested.className = 'nested-results';
      nested.style.width = '100%';
      nested.style.marginTop = '0.35em';
      nested.style.borderCollapse = 'collapse';
      nested.style.border = '1px solid #dee2e6';
      nested.style.backgroundColor = '#fff';
      nested.innerHTML = '<thead><tr><th style="padding:0.4em;border:1px solid #dee2e6;text-align:left">Result</th><th style="padding:0.4em;border:1px solid #dee2e6;text-align:left">Test</th><th style="padding:0.4em;border:1px solid #dee2e6">Duration</th><th style="padding:0.4em;border:1px solid #dee2e6">Links</th><th style="padding:0.4em;border:1px solid #dee2e6">Video</th></tr></thead><tbody></tbody>';
      var nbody = nested.querySelector('tbody');
      for (var k = 0; k < gr.tests.length; k++) {
        var row = gr.tests[k].test.resultsTableRow;
        if (!row || !Array.isArray(row)) continue;
        var innerTr = document.createElement('tr');
        innerTr.className = (gr.tests[k].test.result || '').toLowerCase();
        for (var c = 0; c < row.length; c++) {
          var temp = document.createElement('div');
          temp.innerHTML = row[c];
          var cell = temp.firstChild;
          if (cell) {
            cell.style.border = '1px solid #dee2e6';
            cell.style.padding = '0.4em';
            innerTr.appendChild(cell);
          }
        }
        nbody.appendChild(innerTr);
      }
      td.appendChild(titleDiv);
      td.appendChild(nested);
      tr.appendChild(td);
      fragment.appendChild(tr);
    }
    table.appendChild(fragment);
  }
  function tryRun() {
    var table = document.getElementById('results-table');
    if (table && table.querySelectorAll('tbody').length > 0) {
      runGroupedReport();
      return;
    }
    var attempts = 0;
    var id = setInterval(function() {
      attempts++;
      if (document.getElementById('results-table') && document.getElementById('results-table').querySelectorAll('tbody').length > 0) {
        clearInterval(id);
        runGroupedReport();
      } else if (attempts > 40) {
        clearInterval(id);
      }
    }, 50);
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', tryRun);
  } else {
    tryRun();
  }
})();
"""
    marker = "</footer>"
    if marker in html and script.strip() not in html:
        # Append real </script> from Python so the script tag closes in HTML (script string must not contain </script>)
        html = html.replace(marker, script + "</script>\n  " + marker)
        try:
            path.write_text(html, encoding="utf-8")
        except Exception:
            pass


def _video_path_for_node(nodeid: str, output_dir: str) -> Path | None:
    """Path to video.webm for a test, matching pytest-playwright's output layout."""
    folder = slugify(nodeid)
    if len(folder) > 256:
        folder = folder[:256]
    path = Path(output_dir) / folder / "video.webm"
    return path if path.exists() else None


def _base_url() -> str:
    """Base URL for the banking app (used by playwright's base_url fixture)."""
    return f"{SETTINGS.base_url.rstrip('/')}/"


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Override context args: viewport, timeout, ignore HTTPS errors if needed."""
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 720},
        "ignore_https_errors": True,
    }


@pytest.fixture(scope="session")
def base_url():
    """Session-scoped base URL for navigation."""
    return _base_url()


@pytest.fixture
def login_page(page, base_url):
    """Provide a LoginPage instance navigated to the login screen."""
    login = LoginPage(page)
    login.navigate()
    login.page.get_by_role("button", name="Customer Login").wait_for(state="visible")
    return login


class _DialogCapture:
    """Captures alert messages and accepts dialogs."""

    def __init__(self) -> None:
        self.messages: list[str] = []

    def __call__(self, dialog) -> None:
        self.messages.append(dialog.message)
        dialog.accept()


@pytest.fixture
def accept_dialogs(page):
    """Accept browser alerts and capture their text (for assertions, e.g. customer id)."""
    capture = _DialogCapture()
    page.on("dialog", capture)
    return capture


# --- pytest-html: readable Test column (group by class, then test docstring) and Video column ---

_last_class_in_report: str | None = None


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    """Attach file name and class/test docstrings to the report for the HTML report."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        _path = getattr(item, "path", None)
        if _path is not None:
            report.test_file = getattr(_path, "name", str(_path))
        else:
            _fspath = getattr(item, "fspath", None)
            report.test_file = os.path.basename(str(_fspath)) if _fspath else ""
        report.class_docstring = None
        report.test_docstring = None
        if item.cls and getattr(item.cls, "__doc__", None):
            report.class_docstring = (item.cls.__doc__ or "").strip()
        if getattr(item.function, "__doc__", None):
            report.test_docstring = (item.function.__doc__ or "").strip()


def _test_cell_content(report) -> str | None:
    """Build Test column with group title (file + class doc) and test description; add data attrs for JS grouping."""
    global _last_class_in_report
    test_file = getattr(report, "test_file", "") or ""
    class_doc = getattr(report, "class_docstring", None)
    test_doc = getattr(report, "test_docstring", None)
    if not class_doc and not test_doc:
        return None
    parts = []
    if class_doc and class_doc != _last_class_in_report:
        _last_class_in_report = class_doc
        title_attrs = f' data-test-file="{_escape(test_file)}" data-test-class-doc="{_escape(class_doc)}"'
        parts.append(
            f'<div class="test-group" style="margin-bottom:0.25em"{title_attrs}><strong>{_escape(class_doc)}</strong></div>'
        )
    if test_doc:
        parts.append(
            f'<div class="test-desc" style="margin-top:0.15em;font-weight:normal;margin-left:0.5em">{_escape(test_doc)}</div>'
        )
    return "".join(parts) if parts else None


def _escape(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def pytest_html_results_table_header(cells):
    global _last_class_in_report
    _last_class_in_report = None  # reset so first class in report shows its header
    cells.append("<th>Video</th>")


def pytest_html_results_table_row(report, cells):
    custom_test = _test_cell_content(report)
    if custom_test is not None and len(cells) >= 2:
        cells[1] = f'<td class="col-testId">{custom_test}</td>'
    video_path = (
        _video_path_for_node(report.nodeid, _artifacts_output_dir)
        if hasattr(report, "nodeid") else None
    )
    if video_path:
        rel = video_path.as_posix()
        cells.append(
            f'<td><video controls width="320" height="180" src="{rel}">'
            f'<a href="{rel}">Video</a></video></td>'
        )
    else:
        cells.append("<td></td>")
