import pandas as pd
from src.processing import dataProcessing
#In this test i will create a few data frames with specific errors in them to see
#if the code deals with them as intended

#Testing if rows that must be deleted are so
def test_deletedRows(buildDataFrameProcessing: pd.DataFrame): 
    newDf, deletedRows = dataProcessing(buildDataFrameProcessing)
    assert deletedRows == 2
    assert len(newDf) == 8
    #Row 0 was deleted
    assert 0 not in newDf.index
    #Row 3 was deleted
    assert 3 not in newDf.index

#Testing if rows with errors are marked as such
def test_hasErrors(buildDataFrameProcessing: pd.DataFrame):
    newDf, deletedRows = dataProcessing(buildDataFrameProcessing)
    assert newDf.loc[8, 'Has Errors'] == True
    assert newDf.loc[1, 'Has Errors'] == False

#Testing if invalid values are changed
def test_invalidValues(buildDataFrameProcessing: pd.DataFrame):
    newDf, deletedRows = dataProcessing(buildDataFrameProcessing)
    #Numeric values
    assert len(newDf.loc[newDf['Temperature']<0])==0
    assert len(newDf.loc[newDf['Cycle Time']<0])==0
    assert len(newDf.loc[newDf['Defect Count']<0])==0

    #String values
    assert len(newDf.loc[newDf['Machine ID']==''])==0
    assert len(newDf.loc[newDf['Product ID']==''])==0
    assert len(newDf.loc[newDf['Timestamp']==''])==0
    assert len(newDf.loc[newDf['Production Status']==''])==0

    validStatus=['COMPLETED', 'REJECTED', 'DOWNTIME']
    validMachine=['MC-001','MC-002','MC-003','MC-004','MC-005','MC-006','MC-007','MC-008', 'UNKNOWN']
    validProduct=['PRD-001','PRD-002','PRD-003','PRD-004','PRD-005', 'UNKNOWN']
       
    assert len(newDf.loc[(~newDf['Production Status'].isin(validStatus)) & (newDf['Production Status'].notna())]) == 0
    
    assert len(newDf.loc[(~newDf['Machine ID'].isin(validMachine)) & (newDf['Machine ID'].notna())]) == 0

    assert len(newDf.loc[(~newDf['Product ID'].isin(validProduct)) & (newDf['Product ID'].notna())]) == 0

# Testing imputation and cross-column status/cycle-time rules
def test_imputation(buildDataFrameProcessing: pd.DataFrame):
    newDf, deletedRows = dataProcessing(buildDataFrameProcessing)

    # Row 4: Cycle Time is 0 with missing status becomes 'DOWNTIME'
    assert newDf.loc[4, 'Production Status'] == 'DOWNTIME'

    # Row 5: Status is 'downtime' with missing Cycle Time becomes 0
    assert newDf.loc[5, 'Cycle Time'] == 0

    # Row 6: Missing Cycle Time (non-downtime) imputed with a positive value
    assert pd.notna(newDf.loc[6, 'Cycle Time'])
    assert float(newDf.loc[6, 'Cycle Time']) > 0

    # Row 7: Missing Temperature imputed with a value
    assert pd.notna(newDf.loc[7, 'Temperature'])

    # Row 8: Invalid Product ID, negative Defect Count, negative Temperature
    assert newDf.loc[8, 'Product ID'] == 'UNKNOWN'
    assert pd.isna(newDf.loc[8, 'Defect Count'])
    assert pd.notna(newDf.loc[8, 'Temperature'])
    assert float(newDf.loc[8, 'Temperature']) >= 0
    
# Testing an empty DataFrame with the expected schema
def test_empty_dataframe(emptyDf):
    newDf, deletedRows = dataProcessing(emptyDf)

    assert len(newDf) == 0
    assert deletedRows == 0

# Testing a small DataFrame with no errors at all
def test_all_valid_rows(allValid: pd.DataFrame):
    newDf, deletedRows = dataProcessing(allValid)
    assert deletedRows == 0
    assert len(newDf) == 2
    assert (newDf['Has Errors'] == False).all()