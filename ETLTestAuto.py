import pytest
import pandas as pd

def test_checkDuplicates():
    target_df = pd.read_csv("C://Users//chamu//Desktop//Python//File_handling//ETLAuto_employee_data.csv",sep=",")
    count = target_df.duplicated().sum()
    assert count==0,"Duplicates found - please verify the target"

def test_DataCompleteness():
    target_df = pd.read_csv("C://Users//chamu//Desktop//Python//File_handling//ETLAuto_employee_data.csv",sep=",")
    assert not target_df.empty,"Target has no records,Please verify the target"

def test_deptnoNullValueCheck():
    target_df = pd.read_csv("C://Users//chamu//Desktop//Python//File_handling//ETLAuto_employee_data.csv", sep=",")
    isDeptNoNull = target_df['dept_no'].isnull().any()
    assert isDeptNoNull==False,"Null value found - please verify the target"

def test_empnoForUniqueValueCheck():
    target_df = pd.read_csv("C://Users//chamu//Desktop//Python//File_handling//ETLAuto_employee_data.csv", sep=",")
    totalcount= target_df['emp_id'].count()
    isempiduniqvalcheck = len(target_df['emp_id']).unique()
    assert totalcount == isempiduniqvalcheck,"emp id column doesnt have unique values - please verify the target"
