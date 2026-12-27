import pytest
import pandas as pd
from src.processing import dataProcessing
#In this test i will create a few data frames with specific errors in them to see
#if the code deals with them as intended

def test_deletedRows(buildDataFrame: pd.DataFrame):
    newDf, deletedRows = dataProcessing(buildDataFrame)
    assert deletedRows == 2
    assert len(newDf) == 8
    assert 0 not in newDf.index
    assert 3 not in newDf.index

def test_hasErrors(buildDataFrame: pd.DataFrame):
    newDf, deletedRows = dataProcessing(buildDataFrame)
    assert newDf.loc[8, 'Has Errors'] == True
    assert newDf.loc[1, 'Has Errors'] == False