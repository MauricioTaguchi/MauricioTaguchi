# Maurício Taguchi

[English](https://github.com/MauricioTaguchi/MauricioTaguchi/blob/main/README.md) · [Portfólio](https://mauriciotaguchi.com.br/?lang=pt) · [Currículo](https://mauriciotaguchi.com.br/resume/?lang=pt) · [LinkedIn](https://www.linkedin.com/in/mauriciotaguchi/)

Sou analista de dados em São Paulo. Trabalho com Python, SQL e Power BI.

Fiz estágio na FIPE, na equipe do [Boletim Salariômetro](https://downloads.fipe.org.br/publicacoes/boletim-salariometro-202407.pdf#page=20). Conferia os registros de negociações coletivas e investigava por que os resultados de algumas consultas SQL divergiam das planilhas da equipe.

## Conciliação em Python

No extrato fictício, o [depósito `TX-08`](https://github.com/MauricioTaguchi/data-analytics-platform/blob/main/examples/reconciliation/receipts.csv) é de R$ 88. A [fatura `INV-G`](https://github.com/MauricioTaguchi/data-analytics-platform/blob/main/examples/reconciliation/invoices.csv) está em aberto pelo mesmo valor. Deixei o caso para revisão porque o depósito veio sem o número da fatura.

[Veja os nove casos](https://mauriciotaguchi.com.br/demos/reconciliation/?lang=pt) ou [confira os testes](https://github.com/MauricioTaguchi/data-analytics-platform/blob/main/examples/reconciliation/test_reconcile.py). Um deles verifica se o código `001` mantém os zeros à esquerda na leitura do CSV.

## Renda por estado nas bases de agosto e dezembro

A diferença de rendimento médio mensal entre o Distrito Federal e o Maranhão era de R$ 4.480 na [base de agosto](https://mauriciotaguchi.com.br/demos/income/?edition=2026q1&quarter=202601&lang=pt#df-ma-gap-title) e de R$ 4.564 na [base de dezembro](https://mauriciotaguchi.com.br/demos/income/?quarter=202601&lang=pt#df-ma-gap-title). As duas estimativas são do **primeiro trimestre de 2026**. Guardei a primeira versão no [relatório do Power BI](https://mauriciotaguchi.com.br/case-studies/brazil-income.html?lang=pt#power-bi-validation) para reproduzir a conta original.

## Pedidos duplicados no DataFlow

Na [simulação com cinco linhas](https://mauriciotaguchi.com.br/demos/dataflow/?lang=pt&case=sales-replay), eliminar duplicatas por cliente, data e valor apagaria uma venda legítima de R$ 699. Mantive os pedidos `100003` e `100005` e retirei só a cópia do `100002`. Com essa correção, [a loja virtual passou à frente da física](https://github.com/MauricioTaguchi/data-analytics-platform/blob/main/docs/SALES_REPLAY_CASE.md).

---

Aceito projetos remotos de conciliação e automação de relatórios. Para pedir um orçamento, [me escreva](mailto:mauricioryotoitataguchi@gmail.com) contando o que precisa conferir e até quando.
