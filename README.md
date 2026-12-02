# AccuKnox assessment: Assignment 1

The Python scripts for tasks 1.1 to 1.3. Run them from this folder:

```bash
pip install -r requirements.txt

python books.py          # 1.1: fetches books, saves them in books.db, prints them
python scores.py         # 1.2: fetches scores, prints the average, shows a bar chart
python import_users.py   # 1.3: loads data/users.csv into users.db
```

`books.py` and `scores.py` fetch from a small API I built and hosted on Cloudflare Workers,
https://assignment-mock-api.avijusanjai.workers.dev. Its source is in `api`.

The written answers for assignments 2 and 3 are in `Viju_Sanjai_AccuKnox_Answers.pdf`.
