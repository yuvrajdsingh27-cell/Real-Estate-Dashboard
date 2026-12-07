# 🏠 Real Estate Portal

A property portal built with [Streamlit](https://streamlit.io): browse homes and commercial spaces for sale or rent, see them on a map, shortlist and compare, post your own listing, plan a home loan and explore market trends.

Comes with 160 sample listings across 10 Indian cities (Mumbai, Bengaluru, Delhi, Gurugram, Noida, Pune, Hyderabad, Chennai, Kolkata, Ahmedabad), with prices shown in ₹ lakh / crore.

## Features

| Page | What it does |
|---|---|
| **Home** | Quick search, headline numbers, popular cities, newest listings |
| **Browse Properties** | Filters for buy/rent, city, locality, type, BHK, budget, area, furnishing, possession, verified; keyword search; sorting; pagination; CSV download |
| **Property details** | Pop-up with all facts, amenities, mini map, EMI estimate and an enquiry form |
| **Map View** | Interactive map of listings with hover tooltips (blue = sale, orange = rent) |
| **My Shortlist** | Saved properties with a side-by-side comparison table |
| **Post Property** | Form to publish a sale or rental listing with an optional photo; see your listings and the enquiries they receive |
| **EMI Calculator** | Monthly EMI, total interest, affordability check and a year-by-year repayment chart |
| **Market Insights** | Price per sq ft by city, priciest and most affordable localities, rent heatmap by BHK, supply mix |

## Files

Every file the app needs sits at the top level – there are no sub-folders to upload.

```
app.py                    # Entry point: page setup, navigation, missing-file check
portal_data.py            # Loading/saving data, ₹ formatting, EMI maths
portal_ui.py              # Styles, property cards, details pop-up
page_home.py
page_browse.py
page_map.py
page_shortlist.py
page_post_property.py
page_emi_calculator.py
page_market_insights.py
properties.csv            # Sample listings
requirements.txt          # Python packages Streamlit Cloud installs
README.md
.gitignore                # optional
.streamlit/config.toml    # optional: colour theme and photo upload limit
```

## Run it on your computer

You need Python 3.10 or newer.

```bash
cd "Real Estate Portal"
python -m venv .venv
# Windows:      .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The app opens at http://localhost:8501.

## Put it on GitHub

**Option A – in the browser**

1. Create a repository on GitHub (for example `real-estate-portal`).
2. Click **Add file → Upload files**.
3. Open the unzipped `Real Estate Portal` folder, select **all the files inside it** (Ctrl+A / Cmd+A) and drag them onto the GitHub page.
4. Click **Commit changes**.

The optional theme file lives in the hidden `.streamlit` folder. To include it, drag the `.streamlit` folder itself onto the upload page (turn on "show hidden files" to see it). The app works without it.

**Option B – from the command line**

```bash
cd "Real Estate Portal"
git init
git add .
git commit -m "Real Estate Portal"
git branch -M main
git remote add origin https://github.com/<your-username>/real-estate-portal.git
git push -u origin main
```

> `app.py` must be at the top of the repository, not inside a sub-folder.

## Deploy on Streamlit Community Cloud (free)

1. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub (authorise Streamlit when asked).
2. Click **Create app** (top-right) and choose to deploy from an existing GitHub repository.
3. Choose your repository, branch `main`, and set **Main file path** to `app.py`.
4. Optionally pick a custom URL such as `my-real-estate-portal.streamlit.app`, then click **Deploy**.

Every time you push to GitHub, the live app updates automatically.

## Troubleshooting

- **"Some app files are missing from the repository"** – the app lists exactly which files it can't find. Upload those to the top level of the repo and commit.
- **`ModuleNotFoundError: No module named 'streamlit'` (or pandas, altair, pydeck)** – `requirements.txt` is missing from the repo or isn't at the top level.
- **Any other error** – on Streamlit Cloud click **Manage app** (bottom-right of the app) to see the full log.

## Customising

- **Use your own listings** – replace `properties.csv`, keeping the same column names. `amenities` is a `|`-separated list; `listing_type` is `Sale` or `Rent`; for rentals `price` is the monthly rent.
- **Add a city** – add it with its centre coordinates to `CITY_CENTRES` in `portal_data.py` so it appears on the Post Property page.
- **Photos** – put an image URL in the `image` column; without one, cards show an icon for the property type.
- **Colours** – edit `.streamlit/config.toml` and the CSS block in `portal_ui.py`.

## Good to know

- New listings and enquiries are saved to CSV files in a `data/` folder the app creates. On Streamlit Community Cloud this storage is temporary and is wiped whenever the app restarts or redeploys. For a real launch, move storage to a database (e.g. Supabase, Firebase or Google Sheets) and add user sign-in.
- Shortlists and "My listings" are tied to the visitor's browser session.
- The bundled listings are sample data for demonstration, not real properties.
- If a future Streamlit release breaks something, pin the version that worked in `requirements.txt` (e.g. `streamlit==1.xx.x`).
