# Notebooks Directory

Marimo notebooks for data exploration and analysis.

## Usage

```bash
# Start marimo editor
pixi run marimo-edit

# Or run a specific notebook
pixi run marimo edit notebooks/01_getting_started.py
```

## Notebooks

- `01_getting_started.py`: Introduction to DuckDB with sample queries and visualizations
- `02_duckdb_basics.py`: DuckDB fundamentals including tables, queries, and window functions

## Best Practices

1. Use marimo notebooks for exploration and visualization
2. Move production code to scripts/
3. Marimo notebooks are pure Python files - git-friendly by default
4. Name notebooks descriptively: `01_data_exploration.py`
5. Use `mo.md()` cells to document your analysis
