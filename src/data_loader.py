"""Load one or more raw CSV sales files."""

from pathlib import Path

import pandas as pd


def load_raw_data(raw_dir: Path) -> pd.DataFrame:
    """Read and combine every CSV file in ``raw_dir``."""
    csv_files = sorted(raw_dir.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(
            f"No CSV files found in {raw_dir}. Add one or more sales CSV files "
            "to data/raw/ and run the project again. See README.md for a public "
            "dataset and download instructions."
        )

    frames = []
    for csv_file in csv_files:
        try:
            try:
                frame = pd.read_csv(csv_file, encoding="utf-8-sig")
            except UnicodeDecodeError:
                frame = pd.read_csv(csv_file, encoding="cp1252")
        except (OSError, pd.errors.ParserError, UnicodeDecodeError) as exc:
            raise RuntimeError(f"Could not read CSV file {csv_file}: {exc}") from exc

        if frame.empty:
            raise ValueError(f"CSV file contains no data rows: {csv_file}")
        frame["source_file"] = csv_file.name
        frames.append(frame)

    return pd.concat(frames, ignore_index=True, sort=False)
