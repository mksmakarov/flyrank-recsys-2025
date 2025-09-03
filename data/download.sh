#!/bin/bash

# Manage kaggle credentials locally and download competition data
if [ -f ./data/kaggle.json ]; then
    chmod 600 ./data/kaggle.json
    cp ./data/kaggle.json ~/.kaggle/kaggle.json
    kaggle competitions download -c aeroclub-recsys-2025 -f train.parquet -p ./data
    kaggle competitions download -c aeroclub-recsys-2025 -f test.parquet  -p ./data
else
    echo "kaggle.json file is required. You can generate it and download from personal account in kaggle.com"
fi
