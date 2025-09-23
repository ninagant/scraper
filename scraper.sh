#!/bin/bash

# Set start and end dates
# START_DATE="2025-08-14"
# END_DATE="2025-08-16"

# TODAY=$(date +%Y-%m-%d)

# if [[ "$TODAY" < "$START_DATE" || "$TODAY" > "$END_DATE" ]]; then
#   exit 0
# fi

source /Users/nitininaganti/CODE/scraper/.venv/bin/activate
python /Users/nitininaganti/CODE/scraper/psql_connection.py
deactivate
