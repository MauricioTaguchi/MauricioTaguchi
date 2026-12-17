# Maurício Taguchi

[Em português](https://github.com/MauricioTaguchi/MauricioTaguchi/blob/main/README.pt-BR.md) · [Portfolio](https://mauriciotaguchi.com.br/?lang=en) · [Résumé](https://mauriciotaguchi.com.br/resume/?lang=en) · [LinkedIn](https://www.linkedin.com/in/mauriciotaguchi/)

I’m a data analyst in São Paulo, Brazil. I use Python and SQL to reconcile records and Power BI to build reports.

During my internship at FIPE, I worked with collective bargaining records for the [Salariômetro bulletin](https://downloads.fipe.org.br/publicacoes/boletim-salariometro-202407.pdf#page=20). When two sources disagreed, I traced the difference and wrote down the checks so another researcher could repeat them.

## Two payments for the same amount

In my [reconciliation example](https://mauriciotaguchi.com.br/demos/reconciliation/?lang=en), two deposits of R$240 match different invoices. A third deposit of R$88 matches the amount on an open invoice, but the bank record has no invoice ID. I left it for review.

You can run the [Python script](https://github.com/MauricioTaguchi/data-analytics-platform/tree/main/examples/reconciliation) locally with two sample CSVs. The Excel report lists the source rows for each decision. I used fictional records throughout.

## What changed when IBGE revised its figures?

I saved two releases of Brazil’s earnings data. For the same quarter, Q1 2026, the gap between the Federal District and Maranhão came to R$4,480 in the August extract and R$4,564 in December. I kept the [original Power BI report](https://mauriciotaguchi.com.br/case-studies/brazil-income.html?lang=en#power-bi-validation) so you can compare it with the [revised figures](https://mauriciotaguchi.com.br/demos/income/?lang=en&quarter=202601#df-ma-gap-title).

## Which order was counted twice?

In this [five-row sales example](https://mauriciotaguchi.com.br/demos/dataflow/?lang=en&case=sales-replay), the same customer bought two R$699 monitors on the same day. The order numbers were different, so I kept both. Removing the repeated chair order changed which sales channel led. [See the calculation](https://github.com/MauricioTaguchi/data-analytics-platform/blob/main/docs/SALES_REPLAY_CASE.md).

## Working with me

I take on fully remote projects from Brazil. If you need help matching two exports or automating a monthly report, [email me](mailto:mauricioryotoitataguchi@gmail.com) with a brief description of the files, the result you need and your deadline. You can leave out the records themselves.
