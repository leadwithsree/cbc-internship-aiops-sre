# Day 1: Read the logs

What I built: Today I have built the python script to count requests, paths and status codes from log file.

What it printed: The output shows the number of requests per path, status codes to identify the errors (5xx).

output
======
Service: anna-bakery-orders (Anna Bakery, Chennai), day 2026-12-01
First line: 2026-12-01 00:00:55 GET / 200 50ms
Requests: 6165
Per path: {'/checkout': 1061, '/order': 1052, '/': 1040, '/health': 1036, '/menu': 1014, '/cart': 962}
Status codes: {200: 6113, 500: 3, 504: 49}
Error log lines: 37
Summary: 6165 requests, 52 errors (5xx), 37 error log lines

What I learned: As an SRE engineer, it is important to analyze log files before investigating an issue. This Python script reads one day of logs from the Practice Shop ordering service and counts requests, paths, and status codes.

![output](output_day1.png)


## Learn
- A log line = one event: time, what, result, how long
- Count before you judge: requests, paths, status codes
- Your practice service is the ordering app of your practice shop, its city (set your set number (it is in your classroom))

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-aiops-sre` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-aiops-sre.git` (first time only), then `%cd cbc-internship-aiops-sre` and `!git pull`; in Colab put `!` before every command below.
2. Not done Day 0 yet? Do it first (open Day 0 above): your repo `cbc-internship-aiops-sre` must be on GitHub before you start.
3. Make the folder: `mkdir -p day-01` (it is fine if it is already there).
4. Make the file `day-01/read_logs.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-01/read_logs.py`. Colab: start a new cell with the line `%%writefile day-01/read_logs.py`, paste the script under it and run the cell.
5. Open data/access.log. Copy one line with a 5xx status into README and explain each part.
6. Run it from the repo folder: `python day-01/read_logs.py`. Colab: `!python day-01/read_logs.py`.
7. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day1.png`.
8. When you run it, it makes data/access.log, error.log and deploys.txt.
9. Finish `day-01/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day1.png` and add the line `![output](output_day1.png)`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 1: Read the logs"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Open https://github.com/<your-username>/cbc-internship-aiops-sre/tree/main/day-01 and check your files are there. Copy that address, paste it in the Day 1 box below and press Send. Day 2 opens at once.
12. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-aiops-sre` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Read one day of logs of the your practice shop ordering service and count requests, paths and status codes.

## Run
```
python day-01/read_logs.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
