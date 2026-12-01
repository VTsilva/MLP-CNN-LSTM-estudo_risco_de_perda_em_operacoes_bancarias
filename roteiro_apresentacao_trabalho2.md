# Roteiro de apresentação — Trabalho 2

**Duração prevista:** até 3 minutos  
**Formato:** leitura natural durante a gravação, acompanhando os 10 slides de `apresentacao_html/index.html`.

> As marcações de tempo são referências. Faça pausas curtas e mantenha um ritmo de conversa.

## Slide 1 — Abertura | 00:00–00:10

Olá! Este é o Trabalho 2, continuação do estudo anterior. O objetivo foi comparar redes neurais na previsão de uma série ligada às condições de crédito.

## Slide 2 — O que estamos prevendo? | 00:10–00:27

Usei o subíndice `Credit`, do NFCI, publicado pelo Federal Reserve de Chicago. Ele representa as condições dos mercados de crédito dos Estados Unidos. Não mede diretamente inadimplência nem perdas de uma carteira bancária.

## Slide 3 — Dados e preparação | 00:27–00:43

São 2.913 observações semanais, de 1971 a 2026. Separei pela ordem do tempo: 70% para treino, 20% para validação e 10% para teste. Cada previsão usa as 52 semanas anteriores.

## Slide 4 — Dois experimentos | 00:43–01:08

Fiz dois experimentos. No primeiro, comparei oito arquiteturas para prever a semana seguinte, como MLP, CNN e LSTM. No segundo, previ quatro semanas: comparei sete modelos que geram as saídas diretamente com uma estratégia recursiva. Testei três configurações por rede, com 20 épocas, e escolhi pela menor MAE na validação.

## Slide 5 — Resultado de um passo | 01:08–01:25

Para uma semana à frente, a persistência teve a menor MAE na validação: 0,0111. Entre as redes, a melhor foi a BiLSTM, com 0,0174. Mesmo assim, ficou atrás da persistência.

## Slide 6 — Resultado de quatro passos | 01:25–01:45

Para quatro semanas, a persistência recursiva também venceu, com MAE de 0,0271. Entre os modelos diretos, o melhor foi o Encoder-Decoder LSTM, com 0,0427. No teste, os valores foram 0,0125 e 0,0172, respectivamente.

## Slide 7 — O que é persistência? | 01:45–02:00

Persistência é uma referência simples: prever que o próximo valor será igual ao último observado. Na estratégia recursiva, esse valor é repetido nas quatro semanas. Ela não é treinada; serve para medir se os modelos trazem ganho.

## Slide 8 — O efeito da distância | 02:00–02:14

O erro aumenta à medida que a previsão fica mais distante. A quarta semana apresentou erro maior que a primeira, tanto na persistência quanto no Encoder-Decoder.

## Slide 9 — Comparação final | 02:14–02:36

A validação foi usada para escolher os modelos; o teste ficou reservado para a avaliação final. E não devemos comparar diretamente a MAE de um passo com a de quatro, porque são tarefas diferentes.

## Slide 10 — Conclusão | 02:36–03:00

Concluo que mais complexidade não garantiu melhor previsão. O estudo tem limites: uma única série agregada, janela fixa e busca reduzida. Os resultados não representam previsão direta de inadimplência bancária. Obrigado!

---

## Números de referência

| Experimento | Melhor método geral | MAE validação | MAE teste |
|---|---|---:|---:|
| Um passo | Persistência | 0,011082 | 0,005188 |
| Um passo — melhor rede | BiLSTM | 0,017371 | 0,008621 |
| Quatro passos | Persistência recursiva | 0,027140 | 0,012473 |
| Quatro passos — melhor saída direta | Encoder-Decoder LSTM | 0,042726 | 0,017156 |

**Observação:** a MAE agregada de quatro passos resume quatro valores futuros por origem. Ela não deve ser comparada diretamente à MAE de um passo como se representassem a mesma tarefa.
