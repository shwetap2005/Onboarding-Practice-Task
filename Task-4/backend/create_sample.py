
import pandas as pd


def create_sample_data():
    data = {
        "variant_id": [f"VAR{i:03d}" for i in range(1, 21)],
        "gene": [
            "BRCA1", "TP53", "EGFR", "BRCA2", "MYC",
            "KRAS", "APC", "PTEN", "BRAF", "ALK",
            "ERBB2", "NRAS", "RB1", "CDH1", "VHL",
            "ATM", "KIT", "MET", "RET", "FGFR3"
        ],
        "chrom": [
            "17", "17", "7", "13", "8",
            "12", "5", "10", "7", "2",
            "17", "1", "13", "16", "3",
            "11", "4", "7", "10", "4"
        ],
        "pos": [
            43044295, 7673803, 55249071, 32316461, 127735434,
            25398284, 112175000, 87863113, 140453136, 29443693,
            37880900, 115258747, 48941683, 68845617, 10141779,
            108098366, 55593643, 116412043, 43612012, 1803569
        ],
        "quality_score": [
            95, 88, 72, 91, 65,
            84, 78, 99, 55, 87,
            93, 69, 81, 74, 96,
            89, 62, 90, 77, 85
        ]
    }

    df = pd.DataFrame(data)

    output_path = "sample_variants.parquet"
    df.to_parquet(output_path, engine="pyarrow", index=False)

    print("Sample Parquet file created successfully!")
    print(f"Total rows: {len(df)}")
    print(f"Columns: {list(df.columns)}")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    create_sample_data()
