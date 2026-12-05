from io import BytesIO
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

# Churn is the first column, so the app selects it by default
SAMPLE_CSV = b"""churn,plan
Yes,Basic
No,Basic
No,Premium
No,Premium
"""


def test_app_starts_without_data():
    at = AppTest.from_file("app.py").run(timeout=30)

    assert not at.exception
    assert at.title[0].value == "Customer Retention Analytics"
    assert len(at.metric) == 0


def test_metrics_with_sample_data():
    # AppTest cannot upload files, so the uploader is replaced with sample data
    with patch("streamlit.file_uploader", side_effect=lambda *a, **k: BytesIO(SAMPLE_CSV)):
        at = AppTest.from_file("app.py").run(timeout=30)

    assert not at.exception
    values = {m.label: m.value for m in at.metric}
    assert values == {
        "Customers": "4",
        "Churn rate": "25.0%",
        "Retention rate": "75.0%",
    }
