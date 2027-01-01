# Day 2: Error rate per hour

## What I Built

Today, I developed a Python script called `error_rate.py` to calculate the hourly HTTP 5xx error rate from application log data.

The script processes application logs, groups requests by hour, counts total requests and server-side errors, and identifies the hour with the highest error percentage.

## How It Works

1. Loads application log records using the `ops_data` module.
2. Parses each log entry to extract the timestamp and HTTP status code.
3. Groups requests into 24 hourly buckets.
4. Counts total requests and HTTP 5xx errors for each hour.
5. Calculates the hourly error percentage.
6. Identifies the hour with the highest error rate.

## Key Formula

Error Rate (%) = (Number of 5xx Errors / Total Requests) × 100

## What I Learned

- How to process application logs using Python.
- How to group log records based on time.
- How to classify HTTP 5xx server errors.
- How to calculate hourly error percentages.
- How to use Python dictionaries and lambda functions for data analysis.
- How error-rate analysis helps SRE engineers identify service degradation.

## Key Finding

The script identified 16:00 as the hour with the highest server error rate, reporting 16.5%.

## Why It Matters for SRE

Hourly error-rate analysis helps engineers identify service degradation, investigate incidents, understand failure patterns and develop better monitoring and alerting strategies.

**Day 2 takeaway:** Monitoring the number of errors is useful, but understanding the error rate over time provides better visibility into service reliability.

![output](output_day2.png)

---

## Learn
- 5xx = the server failed the user
- Error % = 5xx / all requests
- Look per hour to see WHEN it went wrong

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-aiops-sre` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-aiops-sre.git` (first time only), then `%cd cbc-internship-aiops-sre` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-02` (it is fine if it is already there).
3. Make the file `day-02/error_rate.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-02/error_rate.py`. Colab: start a new cell with the line `%%writefile day-02/error_rate.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-02/error_rate.py`. Colab: `!python day-02/error_rate.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day2.png`.
6. Write in README: at what hour would you have woken someone up?
7. Finish `day-02/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day2.png` and add the line `![output](output_day2.png)`.
8. Save it on GitHub: `git add .` then `git commit -m "Day 2: Error rate per hour"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
9. Open https://github.com/<your-username>/cbc-internship-aiops-sre/tree/main/day-02 and check your files are there. Copy that address, paste it in the Day 2 box below and press Send. Day 3 opens at once.
10. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-aiops-sre` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Find the hour with the worst error rate for your practice shop.

## Run
```
python day-02/error_rate.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
