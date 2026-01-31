import marimo

__generated_with = "0.19.7"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    _df = mo.sql(
        f"""
        SELECT * 
        FROM read_csv_auto('/home/shekhar/pixi-projects/analytics_using_duckdb/data/raw/movies.csv')
        LIMIT 10
        """
    )
    return


@app.cell
def _(mo):
    _df = mo.sql(
        f"""
        -- Summary of movies dataset
        SELECT 
            COUNT(*) as total_rows,
            COUNT(*) as columns_count,
            'First 10 movies from dataset' as description
        FROM read_csv_auto('/home/shekhar/pixi-projects/analytics_using_duckdb/data/raw/movies.csv')
        LIMIT 10;
        """
    )
    return


@app.cell
def _(mo):
    _df = mo.sql(
        f"""
        -- Query data directly from zip archive using zipfs extension
        SELECT * 
        FROM 'zip:///home/shekhar/pixi-projects/analytics_using_duckdb/data/raw/archive.zip/*.csv'
        LIMIT 100;
        """
    )
    return


@app.cell
def _(mo):
    mo.md("""
    # DuckDB Analytics Exploration

    This notebook demonstrates analytics capabilities using DuckDB.
    """)
    return


@app.cell
def _():
    import duckdb
    return (duckdb,)


@app.cell
def _(duckdb):
    # Initialize DuckDB connection
    con = duckdb.connect(":memory:")
    return (con,)


@app.cell
def _(con, mo):
    mo.md(
        f"""
        ## Database Connection

        Connected to DuckDB: {con}
        """
    )
    return


@app.cell
def _(con, mo):
    # Load data directly from zip archive using DuckDB
    data = con.execute("""
        SELECT * 
        FROM read_csv_auto('/home/shekhar/pixi-projects/analytics_using_duckdb/data/raw/archive.zip/*')
        LIMIT 1000
    """).df()

    mo.md(f"""
    ## Dataset Loaded from archive.zip

    **Rows:** {len(data):,}  
    **Columns:** {len(data.columns)}  
    **Columns:** {", ".join(data.columns.tolist())}
    """)
    return (data,)


@app.cell
def _(data):
    # Preview the data
    data.head(10)
    return


@app.cell
def _(mo):
    # Interactive SQL query input
    sql_input = mo.ui.text_area(
        value="SELECT * FROM data LIMIT 10", label="SQL Query", full_width=True
    )
    sql_input
    return (sql_input,)


@app.cell
def _(con, mo, sql_input):
    # Execute custom SQL query
    if sql_input.value:
        query_result = con.execute(sql_input.value).df()
        mo.ui.table(query_result)
    else:
        mo.md("Enter a SQL query above")
    return


@app.cell
def _(data, mo):
    # Data summary statistics
    mo.md("## Data Summary")
    data.describe()
    return


@app.cell
def _(mo):
    mo.md("""
    ## Next Steps

    - Load your actual data from CSV files
    - Perform analytics queries
    - Create visualizations
    - Export results
    """)
    return


if __name__ == "__main__":
    app.run()
