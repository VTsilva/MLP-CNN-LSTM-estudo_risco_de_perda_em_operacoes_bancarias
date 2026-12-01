# Plano — estruturação do Trabalho 2

**Data:** 29/11/2026  
**Status:** implementação estática concluída; execução de treinamento pendente.

## Objetivo
Estruturar uma cópia editável do notebook do Trabalho 2 na raiz do projeto, usando como base metodológica e de dados o notebook já concluído do Trabalho 1, preservando os arquivos originais.

## Escopo e entradas
- Notebook original do Trabalho 2 e `arquivos_de_contexto/enunciado_e_requisitos.md`.
- Notebook entregue do Trabalho 1 (`victor_silva_trabalho1.ipynb`).
- `README.md`, `AGENTS.md`, contexto documental, Skills e `requirements.txt`.
- CSV Raw NFCI incluído no projeto.

## Decisões de implementação
1. Copiar o notebook do Trabalho 2 para `victor_silva_trabalho2.ipynb` na raiz; manter a fonte em `arquivos_de_contexto/` intacta.
2. Reutilizar `Credit`, lookback de 52 semanas e divisão cronológica 70/20/10.
3. Implementar os oito modelos univariados de um passo exigidos pelo template, com três configurações candidatas por modelo.
4. Implementar a previsão recursiva do melhor modelo de um passo e sete modelos diretos para horizonte de quatro semanas.
5. Usar 20 épocas por configuração e selecionar pela MAE de validação. Não consultar o teste para escolher modelos ou parâmetros.
6. Exportar resultados em subpasta própria `resultados_execucao/trabalho2/`, sem sobrescrever resultados do Trabalho 1.
7. Manter todos os imports em uma única célula com tag `central-imports`.

## Etapas
- Inspecionar documentação e estruturas dos dois notebooks.
- Estruturar e preencher as células indicadas no notebook original.
- Atualizar documentação de execução e decisões do projeto.
- Validar nbformat, sintaxe das células, centralização de imports, presença dos modelos e ausência de outputs herdados.
- Criar ZIP preservando conteúdo do projeto e sem incluir `.venv`.

## Critérios de aceite
- Notebook original do Trabalho 1 não alterado.
- Notebook original do Trabalho 2 preservado em `arquivos_de_contexto/`.
- Cópia de trabalho `victor_silva_trabalho2.ipynb` na raiz com 77 células preenchidas nos locais do template.
- Todos os modelos do roteiro construídos; nenhum placeholder de código permanece.
- Seleção baseada na validação; teste reservado à avaliação final.
- Notebook sintaticamente válido e com execução/outputs limpos.
- ZIP final contém o projeto e os arquivos de contexto; não contém `.venv`.

## Limitações e salvaguardas
- Nenhum treinamento foi executado durante esta tarefa; portanto, não há métricas nem conclusões empíricas de Trabalho 2.
- O horizonte de quatro semanas é uma escolha operacional, sem alegação de sazonalidade anual.
- O grid de três configurações por arquitetura é deliberadamente limitado pelo requisito de no máximo 15 opções.
- Não realizar commit, push, reset ou alteração do remoto.
- Preservar alterações Git preexistentes, inclusive arquivos removidos indicados no status inicial.
