import long_record

daily = long_record.read_tenv3(long_record.INPUT_PATH)
sample_path = long_record.INPUT_PATH.parent / "sample_10.csv"
daily.head(10).to_csv(sample_path, index=False)

daily_reference = long_record.relative_positions(daily, 51413)
sample_reference_path = long_record.INPUT_PATH.parent / "sample_reference_10.csv"
daily_reference.head(10).to_csv(sample_reference_path, index=False)

