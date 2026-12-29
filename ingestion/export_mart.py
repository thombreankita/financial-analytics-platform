from pathlib import Path
import pandas as pd
import duckdb

def export_mart_to_csv(db_path: str, table_name:str , output_path: str) -> None:
    """
    Export a DuckDB table to a CSV file.

    Args:
        db_path: Path to the DuckDB database.
        table_name: Name of the table to export.
        output_path: Destination path for the CSV file.
    """
    conn =  duckdb.connect(db_path,read_only= True)
    df = conn.execute(f"select * from {table_name}").df()
    df.to_csv(output_path,index=False)
    print(f"Row Count: {len(df)}")
    conn.close()

def main() :
    db_path = str(Path(__file__).parent.parent / "dbt_project" / "financial_analytics" / "dev.duckdb")
    out_p =  str(Path(__file__).parent.parent / "data" / "processed" / "mart_daily_fraud_summary.csv")

    export_mart_to_csv(db_path,"mart_daily_fraud_summary",out_p)    

if __name__ == "__main__":
    main()