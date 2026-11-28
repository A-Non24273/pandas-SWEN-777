import pytest

import pandas as pd
import pandas._testing as tm


@pytest.fixture
def nullable_df():
    return pd.DataFrame(
        {
            "a": pd.array([1, 2, pd.NA, 4, 5, pd.NA], dtype="Int64"),
            "b": pd.array([10, pd.NA, 30, 40, pd.NA, 60], dtype="Int64"),
            "c": pd.array([0.5, pd.NA, 1.5, 2.5, pd.NA, 3.5], dtype="Float64"),
        }
    )


def test_mixed_dtype_frame_ops(nullable_df):
    result = nullable_df[["a", "c"]].sum(axis=1)
    expected = pd.Series([1.5, 2.0, 1.5, 6.5, 5.0, 3.5], dtype="Float64")
    tm.assert_series_equal(result, expected)