# Culture by Art

Digital art exhibition for the St. Mary's University Culture by Art event (Dec 10, 2026).
Visitors browse Ethiopia's peoples by language family, open a people's page, and see art,
recordings and films. Students submit work; coordinators approve it before it is shown.

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (Linux/Mac: source .venv/bin/activate)
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_cultures   # language families, branches, census list, themes
python manage.py createsuperuser # coordinator login
python manage.py runserver
```

- Site: http://127.0.0.1:8000/
- Coordinators (approve submissions, edit cultures): http://127.0.0.1:8000/admin/
- Projector: http://127.0.0.1:8000/slideshow/ (click Start, press F for full screen)
- Tests: `python manage.py test exhibit`

## Pages

| URL | What it does |
|---|---|
| `/` | Peoples grouped by language family, with featured cultures and photos |
| `/culture/<slug>/` | One people: story sections with photos, places, art, sources |
| `/gallery/` | All approved works and culture photos, filter by theme |
| `/quiz/` | Random 5 question rounds for 1 to 4 players, including regional flags |
| `/submit/` | Submission form (image, audio, video, or image plus audio) |
| `/slideshow/` | Full-screen projector loop; waits for audio and video to finish |

## Data model

- `LanguageFamily` > `Branch` > `Culture`: the browsing tree
- `Culture.needs_review`, `review_note`, `sources`: accuracy tracking, admin only
- `MediaItem`: every file has `artist`, `license`, `source_url`, `is_own_work` and a `status`
  (pending / approved / rejected). Only approved items appear anywhere public.
- `contact` on submissions is never shown publicly.

## Before the event: verification

Every culture starts with `needs_review = True`. In the admin, filter by "needs review" and:

1. Check the self-name and Amharic spelling with someone from that community.
2. Read the review note. Several entries disagree with the public census table
   (Tembaro, Mareqo/Libido, Dirashe, Tsamai, Gawwada, Chara) or may be duplicates
   (Kwegu / Bacha, Gidole / Dirashe, Messengo / Majang).
3. Untick `needs_review` once confirmed.

Sources used for the starting list: 2007 Ethiopian census list of ethnic groups;
Glottolog; Oxford Handbook of Ethiopian Languages; Britannica, "Ethiopia: Ethnic groups and languages".

## Legal media

- Own work and your own narration recordings: safest.
- Wikimedia Commons: record author and license (CC BY, CC BY-SA, public domain) for each file.
- Pexels / Pixabay: free license; credit anyway.
- Never: YouTube clips, TV footage, commercial music recordings.

## Event-day notes

- Fonts load from Google Fonts. If the venue has no internet, the page falls back to system fonts;
  download Manrope and Noto Sans Ethiopic into `static/` if you want them offline.
- Run on your laptop, connect the projector, open `/slideshow/`.
- For phones via QR code, visitors must be on the same network, or deploy (PythonAnywhere free tier works).

## Photos

Culture photos are linked from Wikimedia Commons and Flickr (found through Openverse), never copied.
Each one is credited with its author and license under the image. A few are non-commercial
(CC BY-NC), which is fine for this exhibition but not for selling prints.
