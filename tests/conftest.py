import pytest
import pandas as pd


@pytest.fixture
def buildDataFrameProcessing():
    test_data = {
        'Timestamp': [
            'invalid date',
            '2026-01-01 08:00:00',
            '2026-01-01 09:00:00',
            '2026-01-01 10:00:00',
            '2026-01-01 11:00:00',
            '2026-01-01 12:00:00',
            '2026-01-01 13:00:00',
            '2026-01-01 14:00:00',
            'invalid_timestamp',
            '2026-01-01 16:00:00',
        ],
        'Machine ID': [
            '',
            'MC-001',
            'MC-002',
            'MC-003',
            'MC-004',
            'MC-005',
            'mc-006',
            'MC-007',
            'MC-008',
            'MC-001',
        ],
        'Product ID': [
            pd.NA,
            'PRD-001',
            'PRD-002',
            'PRD-003',
            'PRD-004',
            'PRD-005',
            'prd-001',
            'PRD-002',
            'PRD-999',
            'PRD-003',
        ],
        'Cycle Time': [
            -100,
            60.0,
            0,
            pd.NA,
            0,
            pd.NA,
            pd.NA,
            55.5,
            64.5,
            62.0,
        ],
        'Production Status': [
            '',
            'COMPLETED',
            'DOWNTIME',
            pd.NA,
            pd.NA,
            'downtime',
            '  completed ',
            'REJECTED',
            'COMPLETED',
            pd.NA,
        ],
        'Defect Count': [
            -5,
            2,
            0,
            1,
            0,
            0,
            3,
            1,
            -3,
            4,
        ],
        'Temperature': [
            40.09,
            72.5,
            68.0,
            70.0,
            69.5,
            71.0,
            74.2,
            pd.NA,
            -5.0,
            70.8,
        ],
    }
    test_df = pd.DataFrame(test_data)
    return test_df

@pytest.fixture
def allValid():
    valid_df = pd.DataFrame({
            'Timestamp': ['2026-01-01 08:00:00', '2026-01-01 09:00:00'],
            'Machine ID': ['MC-001', 'MC-002'],
            'Product ID': ['PRD-001', 'PRD-002'],
            'Cycle Time': [50.0, 55.0],
            'Production Status': ['COMPLETED', 'REJECTED'],
            'Defect Count': [0, 1],
            'Temperature': [70.0, 71.5],
        })
    return valid_df

@pytest.fixture
def emptyDf():
    empty_df = pd.DataFrame(columns=[
            'Timestamp', 'Machine ID', 'Product ID', 'Cycle Time',
            'Production Status', 'Defect Count', 'Temperature'
        ])
    return empty_df