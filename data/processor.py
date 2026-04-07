import pandas as pd

from config import COLUMN_MAPPINGS


def clean_survey_data(df: pd.DataFrame) -> pd.DataFrame:
	if df is None or df.empty:
		return pd.DataFrame()

	cleaned = df.copy()
	cleaned.columns = cleaned.columns.astype(str).str.strip()

	rename_map = {}
	for col in cleaned.columns:
		if col in COLUMN_MAPPINGS:
			rename_map[col] = COLUMN_MAPPINGS[col]
	cleaned = cleaned.rename(columns=rename_map)

	string_cols = cleaned.select_dtypes(include=["object"]).columns
	for col in string_cols:
		cleaned[col] = cleaned[col].fillna("").astype(str).str.strip()

	if "age" in cleaned.columns:
		cleaned["age"] = pd.to_numeric(cleaned["age"], errors="coerce")
		cleaned = cleaned.dropna(subset=["age"])
		cleaned["age"] = cleaned["age"].astype(int)

	return cleaned.reset_index(drop=True)

