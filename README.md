# Maurício Taguchi

[Em português](https://github.com/MauricioTaguchi/MauricioTaguchi/blob/main/README.pt-BR.md) · [Portfolio](https://mauriciotaguchi.com.br/?lang=en) · [Résumé](https://mauriciotaguchi.com.br/resume/?lang=en) · [LinkedIn](https://www.linkedin.com/in/mauriciotaguchi/)

I’m a data analyst based in São Paulo, Brazil. I work with Python, SQL and Power BI.

During my internship at FIPE, I worked on the [Salariômetro bulletin](https://downloads.fipe.org.br/publicacoes/boletim-salariometro-202407.pdf#page=20). I checked collective bargaining records and traced differences between the results of SQL queries and the spreadsheets the researchers used.

## Reconciling payments in Python

Deposit [`TX-08`](https://github.com/MauricioTaguchi/data-analytics-platform/blob/main/examples/reconciliation/receipts.csv) in my sample statement is for R$88. [Invoice `INV-G`](https://github.com/MauricioTaguchi/data-analytics-platform/blob/main/examples/reconciliation/invoices.csv) is still open for the same amount. I left the deposit for review because the bank record has no invoice number.

[Inspect all nine cases](https://mauriciotaguchi.com.br/demos/reconciliation/?lang=en) or [read the tests](https://github.com/MauricioTaguchi/data-analytics-platform/blob/main/examples/reconciliation/test_reconcile.py). One checks that the CSV reader preserves the leading zeros in an invoice ID like `001`.

## Comparing two estimates of the earnings gap in Brazil

The gap in average monthly earnings between the Federal District and Maranhão was R$4,480 in the [August extract](https://mauriciotaguchi.com.br/demos/income/?edition=2026q1&quarter=202601&lang=en#df-ma-gap-title) and R$4,564 in the [December extract](https://mauriciotaguchi.com.br/demos/income/?quarter=202601&lang=en#df-ma-gap-title). Both estimates cover **Q1 2026**. I kept the August data in my [Power BI report](https://mauriciotaguchi.com.br/case-studies/brazil-income.html?lang=en#power-bi-validation) so you can reproduce the original result.

## Duplicate orders in DataFlow

In this [five-row example](https://mauriciotaguchi.com.br/demos/dataflow/?lang=en&case=sales-replay), matching solely on customer, date and amount would discard a valid R$699 sale and [put the wrong sales channel in first place](https://github.com/MauricioTaguchi/data-analytics-platform/blob/main/docs/SALES_REPLAY_CASE.md). I kept orders `100003` and `100005` and removed only the extra copy of `100002`.

---

I take on remote freelance projects in reconciliation and reporting automation. For a quote, [email me](mailto:mauricioryotoitataguchi@gmail.com) with a brief description of the work and your deadline.
