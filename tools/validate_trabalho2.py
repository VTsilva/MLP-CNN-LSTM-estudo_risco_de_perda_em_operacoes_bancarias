"""Static structure and syntax validation for the Work 2 notebook; does not train models."""
from __future__ import annotations
import ast
import json
from pathlib import Path
import nbformat

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "victor_silva_trabalho2.ipynb"
REQUIRED_SINGLE = {"mlp_1", "mlp_2", "cnn", "lstm", "stacked_lstm", "bilstm", "cnn_lstm", "convlstm"}
REQUIRED_MULTI = {"mlp_1", "mlp_2", "cnn", "lstm", "stacked_lstm", "bilstm", "encoder_decoder_lstm"}


def main() -> None:
    notebook = nbformat.read(NOTEBOOK, as_version=4)
    nbformat.validate(notebook)
    if len(notebook.cells) != 77:
        raise SystemExit(f"Esperadas 77 células preservando o roteiro; encontradas {len(notebook.cells)}")

    cell_ids = [cell.get("id") for cell in notebook.cells]
    if any(not value for value in cell_ids) or len(cell_ids) != len(set(cell_ids)):
        raise SystemExit("Todas as células precisam ter IDs únicos e não vazios.")

    designated = [i for i, cell in enumerate(notebook.cells)
                  if cell.cell_type == "code" and "central-imports" in cell.get("metadata", {}).get("tags", [])]
    if len(designated) != 1:
        raise SystemExit(f"Esperada uma célula central-imports; encontradas: {designated}")

    import_cells = []
    code_sources = []
    for index, cell in enumerate(notebook.cells):
        if cell.cell_type != "code":
            continue
        if cell.execution_count is not None or cell.outputs:
            raise SystemExit(f"A célula {index} contém execução/output herdado; a cópia deve iniciar limpa.")
        try:
            tree = ast.parse(cell.source or "")
        except SyntaxError as exc:
            raise SystemExit(f"Erro de sintaxe na célula {index}: {exc}") from exc
        if any(isinstance(node, (ast.Import, ast.ImportFrom)) for node in ast.walk(tree)):
            import_cells.append(index)
        code_sources.append(cell.source or "")
    if import_cells != designated:
        raise SystemExit(f"Imports devem existir somente na célula {designated}; encontrados em {import_cells}")

    source = "\n".join(code_sources)
    markdown = "\n".join(cell.source for cell in notebook.cells if cell.cell_type == "markdown")
    missing_single = sorted(model for model in REQUIRED_SINGLE if f'"{model}"' not in source)
    missing_multi = sorted(model for model in REQUIRED_MULTI if f'"{model}"' not in source)
    if missing_single or missing_multi:
        raise SystemExit(f"Modelos ausentes: single={missing_single}; multi={missing_multi}")
    for forbidden in ("#codigo Passo", "#codigo comum", "RESPONDA AQUI"):
        if forbidden in source or forbidden in markdown:
            raise SystemExit(f"Placeholder não resolvido: {forbidden}")
    if "GRID_EPOCHS = 20" not in source or "HORIZON_STEPS = 4" not in source:
        raise SystemExit("Parâmetros principais de execução não encontrados.")
    if "## PASSO 3" not in markdown or "## PASSO 4" not in markdown or "## PASSO 5" not in markdown:
        raise SystemExit("Seções principais do Trabalho 2 não estão presentes.")
    if not notebook.cells[0].source.startswith("# Trabalho 2"):
        raise SystemExit("A primeira célula não contém a capa do Trabalho 2.")

    print(
        f"Notebook Trabalho 2 válido: {len(notebook.cells)} células; "
        f"imports centralizados na célula {designated[0]}; "
        f"{len(REQUIRED_SINGLE)} modelos de um passo e {len(REQUIRED_MULTI)} modelos diretos multistep; "
        "nenhum treinamento executado."
    )


if __name__ == "__main__":
    main()
