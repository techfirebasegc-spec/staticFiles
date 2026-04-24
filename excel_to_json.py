import pandas as pd
import json

def excel_to_json(
    excel_file,
    output_file="json/tests.json",
    sheet_name=0,
    orient="records"
):
    try:
        # Read only once
        df = pd.read_excel(excel_file, sheet_name=sheet_name)

        # Replace NaN efficiently
        df = df.fillna("")

        # Convert ALL datetime columns at once (faster)
        datetime_cols = df.select_dtypes(include=["datetime64[ns]", "datetime64"]).columns
        df[datetime_cols] = df[datetime_cols].astype(str)

        # Convert to dict
        data = df.to_dict(orient=orient)

        # Write MINIFIED JSON (no indent → saves space)
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, separators=(",", ":"))

        print(f"✅ Converted → {output_file} (optimized)")

    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    excel_to_json("dataset/tests.xlsx", "json/tests.json")