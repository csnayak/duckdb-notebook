# Data Directory

## Structure

- **raw/** - Original, immutable source data
  - CSV, JSON, Parquet files
  - Never modify files in this directory
  - Document data sources in data dictionary

- **processed/** - Cleaned and transformed data
  - Results of ETL/data cleaning scripts
  - Ready for analysis
  - Should be reproducible from raw data

## Best Practices

1. Keep raw data unchanged
2. Document all transformations
3. Use scripts to process data (in `scripts/` directory)
4. Version control small datasets, use .gitignore for large files
