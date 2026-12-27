import pandas as pd
from src.processing import dataProcessing
from src.analytics import analysis

def testingWithErrors(buildDataFrameProcessing):
    processed, deletedRows=dataProcessing(buildDataFrameProcessing)
    results=analysis(processed, deletedRows)
    expectedResults={
        "Total number of input records": 10,
        "Average production time": 60.5,
        "Total defects": 10,
        "Production count by machine": {
            "MC-001": 2,
            "MC-006": 1,
            "MC-007": 1,
            "MC-008": 1,
        },
        "Percentage of records with error": 80.0,
    }
    assert expectedResults == results

def testingAllValid(allValid):
    processed, deletedRows=dataProcessing(allValid)
    results=analysis(processed, deletedRows)
    expectedResults={
        "Total number of input records": 2,
        "Average production time": 52.5,
        "Total defects": 1,
        "Production count by machine": {
            "MC-001": 1,
            "MC-002": 1,
        },
        "Percentage of records with error": 0.0,
    }
    assert expectedResults == results

def testingEmpty(emptyDf):
    processed, deletedRows=dataProcessing(emptyDf)
    results=analysis(processed, deletedRows)
    expectedResults={
        "Total number of input records": 0,
        "Average production time": 0.0,
        "Total defects": 0,
        "Production count by machine": {},
        "Percentage of records with error": 0.0,
    }
    assert expectedResults == results