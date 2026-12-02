# A/B Test Plan: Site Name Test

**Course:** MKTG:4400 Digital Marketing, Project Deliverable 3
**Plan committed:** 1 December 2026 (after the 9 November plan deadline; see "Timing disclosure" below)

## Timing disclosure

This plan is being committed on 1 December 2026, which is later than the 9 November deadline. No trial data from the real test existed when this plan was committed. Two pipeline-check trials were run earlier the same day to confirm the script and API key worked (`test_results.csv`). They are excluded from all analysis.

## 1. Page and element being changed

- **Page:** the home page.
- **Single element:** the site name, replaced everywhere it appears on the page (header, title tag, h1, body text, footer).
- **Version A (control):** the current name, **Rink Ready**.
- **Version B (variant):** the new name, **Hockey for Her**.
- Everything else is identical word for word, including the fictional-site notice. Version B lives at `home-b.html` with a `noindex` tag and is left out of `sitemap.xml`, so it does not compete with version A in search.
- **Version A address:** (https://savvleebrown-oss.github.io/rink-ready/)
- **Version B address:** (https://savvleebrown-oss.github.io/rink-ready/home-b.html)

## 2. Hypothesis and reasoning

**Prediction:** AI visitors shown version B (Hockey for Her) will give a higher average 1-7 rating for how likely they are to keep using the site than AI visitors shown version A (Rink Ready). I predict B will be higher by at least 0.5 points.

**Reasoning:** The site is an information site that teaches women about ice hockey. "Hockey for Her" states both the topic (hockey) and the audience (women) in the name itself, so a woman who is curious about the sport can tell right away that the site is meant for her. It also contains the main keyword "hockey", which people are likely to search for. "Rink Ready" suggests the sport but does not name the audience or the main keyword, so it asks the visitor to work out who the site is for.

**This could be wrong:** A name that mentions gender could come across as less welcoming or less serious to some visitors, and "Rink Ready" may feel more action-oriented. If the A and B ratings are about the same, or A is higher, the hypothesis is not supported.

## 3. Visitors, prompt, and assignment

- **Model:** `claude-sonnet-5-5` via the Anthropic API, the same model for every trial. Default settings, no system prompt, `max_tokens` 300.
- **Fresh conversation:** every trial is a separate API call with no memory of earlier trials.
- **Persona and exact prompt** (identical in every trial, word for word, except the page text):

```
You are a woman in your 20s or 30s who is curious about ice hockey and wants to learn how to get started. You are searching online for a website that teaches beginners about the sport.
Read the web page below and decide how likely you are to keep using this website to learn about ice hockey.
First line: RATING: <number from 1 (very unlikely) to 7 (very likely)>
Second line: one sentence of reasoning.

PAGE:
[full visible text of page A or page B]
```

- **Page shown:** the full visible text of the home page, pasted in. `page_A.txt` for version A and `page_B.txt` for version B. The two files differ only in the site name.
- **Assignment:** a list of 120 trials (60 A, 60 B) was shuffled at random with Python's `random.SystemRandom` and saved as `assignments.csv` before any trial was run. The script reads each trial's version from that list.

## 4. Primary outcome

One primary outcome: the **1 to 7 rating** in the first line of the response, from "very unlikely" to "very likely" to keep using the site. It is read directly from the `RATING:` line. The one-sentence reasoning is recorded but is not analyzed as an outcome.

If a response has no readable rating, the row is kept in the data, the rating is left blank, and it is logged. Blank ratings are left out of the averages. If either version ends up with fewer than 50 valid ratings, I will rerun only the failed trial numbers with the same prompt and settings, and log it.

## 5. Sample size and timing

- **Sample size:** 60 trials per version, 120 in total (the minimum is 50 per version).
- **Collect all of it:** no stopping early, no looking at averages partway through.
- **Expected completion:** 1 December 2026, in a single run of roughly 10 to 20 minutes.

## 6. Comparison and decision rule

- **Comparison:** mean rating of B minus mean rating of A, tested with a two-sided Welch t-test at alpha = 0.05.
- **Robustness check (not the primary test):** a Mann-Whitney U test, because ratings on a 1 to 7 scale are not perfectly numeric.
- **Support for the hypothesis:** B's mean rating is higher than A's and the p-value is below 0.05.
- **Not supported:** any other result, including a higher mean for B that is not significant. I will report it as it is, including the size of the difference and why a sample of 60 per version may be too small to detect a small effect.

## 7. Limits to report

- An AI visitor reads the page once in a clean context. A real person finds a name through search results, word of mouth, and repeated exposure.
- AI models may react strongly to keywords such as "hockey" and "for Her", and they may be agreeable, so this test measures how the wording lands, not real behavior.
- This test does not measure search ranking or click-through from search results. My expectation that "Hockey for Her" may appear in more searches cannot be tested here. That would need Search Console data over time.

## 8. Changes after launch

Any change made after the test starts will be recorded in the report with its date and the reason.
