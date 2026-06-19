import pandas as pd

REQUIRED_COLUMNS = [
    "Pregnancies", "Glucose", "BloodPressure", "SkinThickness",
    "Insulin", "BMI", "DiabetesPedigreeFunction", "Age"
]

VALID_RANGES = {
    "Glucose": (0, 300),
    "BloodPressure": (0, 200),
    "BMI": (0, 80),
    "Age": (0, 120),
}

class ValidationResult:
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.row_count = 0
        self.cleaned_df = None

    def to_dict(self):
        return {
            "row_count": self.row_count,
            "errors": self.errors,
            "warnings": self.warnings,
        }

def validate_and_clean(df: pd.DataFrame) -> ValidationResult:
    result = ValidationResult()
    result.row_count = len(df)

    # 1. Check required columns exist
    missing_cols = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing_cols:
        result.errors.append(f"Missing required columns: {missing_cols}")
        return result

    # 2. Check for nulls
    null_counts = df[REQUIRED_COLUMNS].isnull().sum()
    for col, count in null_counts.items():
        if count > 0:
            result.warnings.append(f"{col} had {count} missing values — imputed with median")
            df[col] = df[col].fillna(df[col].median())

    # 3. Check value ranges
    for col, (low, high) in VALID_RANGES.items():
        out_of_range = df[(df[col] < low) | (df[col] > high)]
        if len(out_of_range) > 0:
            result.warnings.append(
                f"{col} had {len(out_of_range)} out-of-range values — clipped to valid range"
            )
            df[col] = df[col].clip(lower=low, upper=high)

    # 4. Replace biologically-invalid zeros with median
    zero_invalid_cols = ["Glucose", "BloodPressure", "BMI"]
    for col in zero_invalid_cols:
        zero_count = (df[col] == 0).sum()
        if zero_count > 0:
            result.warnings.append(f"{col} had {zero_count} invalid zero values — imputed")
            df[col] = df[col].replace(0, df[col].median())

    result.cleaned_df = df
    return result