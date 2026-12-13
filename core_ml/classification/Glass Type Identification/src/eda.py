"""Utility functions for exploratory data analysis."""

from __future__ import annotations

from typing import NamedTuple

import pandas as pd


class FeatureTypes(NamedTuple):
    """Categorized column names of a DataFrame."""

    categorical: list[str]
    numerical: list[str]


def get_feature_types(df: pd.DataFrame) -> FeatureTypes:
    """Separate the categorical and numerical columns of a DataFrame.

    Columns are classified by dtype: object and category columns are
    treated as categorical, numeric columns as numerical.

    Args:
        df: The DataFrame to inspect.

    Returns:
        A FeatureTypes instance with the categorical and numerical
        column names.
    """
    categorical = df.select_dtypes(include=["object", "category"]).columns.tolist()
    numerical = df.select_dtypes(include=["number"]).columns.tolist()
    return FeatureTypes(categorical=categorical, numerical=numerical)
