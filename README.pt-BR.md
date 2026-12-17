# Maurício Taguchi

[English](https://github.com/MauricioTaguchi/MauricioTaguchi/blob/main/README.md) · [Portfólio](https://mauriciotaguchi.com.br/?lang=pt) · [Currículo](https://mauriciotaguchi.com.br/resume/?lang=pt) · [LinkedIn](https://www.linkedin.com/in/mauriciotaguchi/)

Sou analista de dados em São Paulo. Uso Python e SQL para conferir registros de fontes diferentes e preparo relatórios no Power BI.

No estágio na FIPE, trabalhei com dados de negociações coletivas para o [Boletim Salariômetro](https://downloads.fipe.org.br/publicacoes/boletim-salariometro-202407.pdf#page=20). Quando os números de duas bases não batiam, eu procurava a origem da diferença e anotava como tinha feito a conferência. Assim, outra pessoa da equipe conseguia repetir a análise.

## Dois depósitos de R$ 240

No meu [exemplo de conciliação](https://mauriciotaguchi.com.br/demos/reconciliation/?lang=pt), identifiquei a fatura de cada depósito pelo código que veio no extrato. Já o depósito de R$ 88 tinha o mesmo valor de uma fatura em aberto, mas veio sem o código. Deixei esse caso para revisão.

O [programa em Python](https://github.com/MauricioTaguchi/data-analytics-platform/tree/main/examples/reconciliation) usa dois arquivos CSV com dados fictícios. Na planilha que ele gera, dá para localizar a linha de origem de cada registro.

## O que mudou depois da revisão do IBGE?

Guardei duas versões da série de rendimentos. Para o primeiro trimestre de 2026, a diferença entre o Distrito Federal e o Maranhão era de R$ 4.480 na base que baixei em agosto. Na versão de dezembro, ficou em R$ 4.564. Mantive o [relatório original do Power BI](https://mauriciotaguchi.com.br/case-studies/brazil-income.html?lang=pt#power-bi-validation) para permitir a comparação com os [dados revisados do mesmo trimestre](https://mauriciotaguchi.com.br/demos/income/?lang=pt&quarter=202601#df-ma-gap-title).

## Qual pedido entrou duas vezes na soma?

Na [simulação de vendas do DataFlow](https://mauriciotaguchi.com.br/demos/dataflow/?lang=pt&case=sales-replay), uma cliente comprou dois monitores de R$ 699 no mesmo dia. Mantive as duas compras porque os pedidos tinham números diferentes. A duplicata era a venda de uma cadeira. Quando retirei a linha repetida, o canal online passou à frente da loja física. [Confira a conta](https://github.com/MauricioTaguchi/data-analytics-platform/blob/main/docs/SALES_REPLAY_CASE.md).

## Trabalhos por projeto

Se você precisa cruzar duas planilhas ou automatizar um relatório mensal, [me escreva](mailto:mauricioryotoitataguchi@gmail.com). Trabalho de forma remota. Para começar, basta dizer quais arquivos você usa, o que precisa receber e até quando. Pode deixar os dados de fora dessa primeira conversa.
