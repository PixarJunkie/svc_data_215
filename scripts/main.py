"""
script title: main.py
author: kyle chinn
last updated: 2/26/26

This script runs the full pipeline for ************
"""

#Import packages 
import pandas as pd
from io import StringIO
import boto3
import config
import os

#Create AWS S3 client
s3_client = config.create_client('s3')

#Get data from S3 
file = config.get_obj(s3_client, 'gaming_data/games.csv')
#Create dataframe with file from S3
df = pd.read_csv(StringIO(file))

#Print gaming_df.head()
print(gaming_df.head())