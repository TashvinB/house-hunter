# House Hunter — Streamlit deployment package

4-bed, 2-bath, 2-car freestanding houses up to $1,000,000, compared by
price per square metre across five cities: Gold Coast, Brisbane, Perth,
Canberra (Greater region) and Melbourne.

## What's in this folder

- `app.py` — the Streamlit app (city switcher, mortgage estimator,
  suburb summary, best value by $/m², cross-city comparison)
- `gold-coast-sales.csv` — 131 sales, 11 Sep–11 Dec 2026, median $930,000
- `brisbane-sales.csv` — 68 sales, 11 Sep–10 Dec 2026, median $866,000
- `perth-sales.csv` — 67 sales, 17 Sep–8 Dec 2026, median $837,500
- `canberra-sales.csv` — 131 sales, 11 Sep–10 Dec 2026, median $958,750
- `melbourne-sales.csv` — 665 sales, 11 Sep–11 Dec 2026, median $744,500
- `requirements.txt` — pinned versions (Streamlit 1.68.0, pandas 3.1.2)

All data is sold prices from public sale records. Melbourne is a sample,
not a census (September–early October is under-covered in places).
Canberra covers the Greater Canberra region, including a few NSW sales
just over the border. Medians are for the under-$1M 4-bed sample only,
not city-wide medians.

## Run it locally

```
pip install streamlit pandas
streamlit run app.py
```

## Publish it free on Streamlit Community Cloud

1. Create a free GitHub account (github.com) if you don't have one.
2. Create a new **public** repository (e.g. `house-hunter`) and upload
   every file in this folder to it.
3. Go to share.streamlit.io and sign in (email code, Google or GitHub).
4. Click **Create app**, choose the repository, branch (`main`) and
   file (`app.py`). Pick an app address, e.g. `house-hunter`.
5. Click **Deploy**. It's live in a few minutes at
   `house-hunter.streamlit.app`.

## Updating the data

Replace the CSV files in the GitHub repo with fresh ones and the app
updates itself automatically — no redeploy needed.

## Know before you share it

- Free tier: no cost, no paid tier exists.
- The app sleeps after 12 hours without a visitor. The next visitor
  clicks to wake it and waits 30–60 seconds.
- No custom domains: the address always ends in `.streamlit.app`.
- The repo is public, so anyone can read the code. There are no
  passwords, keys or private data in this folder.

Not financial advice — do your own checks before buying.
