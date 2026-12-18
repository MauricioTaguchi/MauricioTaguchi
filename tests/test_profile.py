"""Verify both READMEs against sibling checkouts without contacting any website."""

import csv
import re
import unittest
from decimal import Decimal
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HERE = Path(__file__).resolve().parents[1]
FLOW = HERE.parent / "data-analytics-platform"
INCOME = HERE.parent / "analise-renda-brasil"
SITE = HERE.parent / "portfolio/docs"
EDITIONS = {"pt": "README.pt-BR.md", "en": "README.md"}


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def gap(path):
    values = {
        row["state_code"]: Decimal(row["income_real_brl"])
        for row in rows(path) if row["quarter_code"] == "202601"
    }
    return values["53"] - values["21"]


class ProfileExamples(unittest.TestCase):
    def test_links(self):
        for lang, filename in EDITIONS.items():
            body = (HERE / filename).read_text(encoding="utf-8")
            routes = set()
            for target in re.findall(r"\]\((https://[^)]+)\)", body):
                url = urlsplit(target)
                if url.hostname == "github.com":
                    owner, repo, kind, ref, relative = url.path.strip("/").split("/", 4)
                    self.assertEqual((owner, kind, ref), ("MauricioTaguchi", "blob", "main"))
                    self.assertTrue((HERE.parent / repo / relative).is_file(), target)
                if url.hostname == "mauriciotaguchi.com.br":
                    page = SITE / url.path.lstrip("/")
                    if page.is_dir():
                        page = page / "index.html"
                    html = page.read_text(encoding="utf-8")
                    if url.fragment:
                        self.assertIn(f'id="{url.fragment}"', html, target)
                    params = parse_qs(url.query)
                    self.assertEqual(params["lang"], [lang], target)
                    if url.path == "/demos/income/":
                        self.assertEqual(params["quarter"], ["202601"])
                    if url.path == "/demos/dataflow/":
                        self.assertEqual(params["case"], ["sales-replay"])
                    routes.add((url.path, params.get("edition", [""])[0]))
            self.assertTrue({("/resume/", ""), ("/demos/reconciliation/", ""),
                             ("/demos/income/", "2026q1"), ("/demos/income/", ""),
                             ("/demos/dataflow/", "")} <= routes, filename)

    def test_amounts_and_identifiers(self):
        bank = FLOW / "examples/reconciliation"
        receipt, = [r for r in rows(bank / "receipts.csv") if r["transaction_id"] == "TX-08"]
        invoice, = [r for r in rows(bank / "invoices.csv") if r["invoice_id"] == "INV-G"]
        self.assertEqual(receipt["invoice_id"], "")
        self.assertEqual(receipt["amount_cents"], invoice["amount_cents"])
        self.assertFalse(any(r["invoice_id"] == "INV-G" for r in rows(bank / "receipts.csv")))
        sales = rows(FLOW / "frontend/src/samples/sales-replay.csv")
        self.assertEqual(len(sales), 5)
        chairs = [r for r in sales if r["order_id"] == "100002"]
        self.assertEqual(len(chairs), 2)
        self.assertEqual(chairs[0], chairs[1])
        monitors = [r for r in sales if r["order_id"] in {"100003", "100005"}]
        self.assertEqual({r["order_id"] for r in monitors}, {"100003", "100005"})
        self.assertEqual(len({(r["customer"], r["order_date"], r["total"]) for r in monitors}), 1)
        august = gap(INCOME / "dashboard/power-bi/snapshot_q1_2026.csv")
        december = gap(INCOME / "data/staging/income_by_state_quarter.csv")
        for lang, filename in EDITIONS.items():
            body = (HERE / filename).read_text(encoding="utf-8")
            for identifier in ("TX-08", "INV-G", "100002", "100003", "100005"):
                self.assertIn(f"`{identifier}`", body)
            amounts = re.findall(r"R\$\s*([0-9]+(?:[.,][0-9]+)*)", body)
            separator = "." if lang == "pt" else ","
            expected = [Decimal(invoice["amount_cents"]) / 100]
            expected.extend([august, december, Decimal(monitors[0]["total"])])
            self.assertEqual([Decimal(n.replace(separator, "")) for n in amounts], expected, filename)


if __name__ == "__main__":
    unittest.main()
