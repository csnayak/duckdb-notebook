# DuckDB Analytics Project

A data analytics environment using DuckDB, Python, and modern tooling.

## 🚀 Quick Start

```bash
# Install dependencies
pixi install

# Open DuckDB UI
pixi run duckdb-ui

# Run Python scripts
pixi run python scripts/your_script.py
```

## 📁 Project Structure

```
.
├── data/
│   ├── raw/           # Original, immutable data
│   └── processed/     # Cleaned, transformed data
├── sql/
│   ├── queries/       # SQL queries and analysis
│   └── schemas/       # Table definitions
├── scripts/           # Python analytics scripts
├── notebooks/         # Jupyter notebooks for exploration
├── outputs/
│   ├── reports/       # Generated reports
│   └── visualizations/ # Charts and graphs
├── databases/         # DuckDB database files
└── pixi.toml         # Environment configuration
```

## 🛠️ Environment

- **Python**: 3.13
- **DuckDB**: 1.4.3+
- **ADBC**: Installed via dbc
- **Shell**: Zsh with Starship prompt (Catppuccin theme)

## 📊 Usage

### Working with DuckDB

```python
import duckdb

# Connect to database
con = duckdb.connect('databases/analytics.duckdb')

# Run queries
result = con.execute("SELECT * FROM my_table").df()
```

### Using ADBC

```python
from adbc_driver_manager import dbapi

# Connect via ADBC
con = dbapi.connect(driver="duckdb", db="databases/analytics.duckdb")
```

## 🎨 Features

- ✅ Isolated Python environment via Pixi
- ✅ DuckDB with ADBC driver support
- ✅ Custom Starship prompt for project context
- ✅ VS Code integration with recommended extensions
- ✅ Organized folder structure for analytics workflows

## 📝 Notes

- Raw data should never be modified - always create processed versions
- Database files are gitignored by default
- Use notebooks for exploration, scripts for production code
