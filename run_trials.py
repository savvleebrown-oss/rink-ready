import csv, os, sys, time, datetime
import anthropic

MODEL = "claude-sonnet-5-5"   # same model for ALL trials; record it in your report
PERSONA = "You are a woman in your 20s or 30s who is curious about ice hockey and wants to learn how to get started. You are searching online for a website that teaches beginners about the sport."

PROMPT = PERSONA + """
Read the web page below and decide how likely you are to keep using this website to learn about ice hockey.
First line: RATING: <number from 1 (very unlikely) to 7 (very likely)>
Second line: one sentence of reasoning.

PAGE:
{page}"""

test_mode = len(sys.argv) > 1 and sys.argv[1] == "test"
OUT = "test_results.csv" if test_mode else "results.csv"

client = anthropic.Anthropic()   # reads ANTHROPIC_API_KEY from your terminal
pages = {"A": open("page_A.txt", encoding="utf-8").read(),
         "B": open("page_B.txt", encoding="utf-8").read()}
rows = list(csv.DictReader(open("assignments.csv", encoding="utf-8")))
if test_mode:
    rows = rows[:2]

# Resume support: skip trials already saved if the script gets interrupted
done = set()
if os.path.exists(OUT):
    done = {r["trial"] for r in csv.DictReader(open(OUT, encoding="utf-8"))}

new_file = not os.path.exists(OUT)
with open(OUT, "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    if new_file:
        w.writerow(["trial", "version", "timestamp", "model", "rating", "raw_output"])
    for r in rows:
        if r["trial"] in done:
            continue
        text = ""
        for attempt in range(3):
            try:
                resp = client.messages.create(
                    model=MODEL, max_tokens=300,
                    messages=[{"role": "user",
                               "content": PROMPT.format(page=pages[r["version"]])}])
                text = resp.content[0].text
                break
            except Exception as e:
                text = f"ERROR: {e}"
                time.sleep(5)
        rating = ""
        try:
            rating = int(text.split("RATING:")[1].split()[0])
        except Exception:
            pass   # keep the row, leave rating blank, note it in your log
        w.writerow([r["trial"], r["version"], datetime.datetime.now().isoformat(),
                    MODEL, rating, text.replace("\n", " | ")])
        f.flush()
        print(r["trial"], r["version"], rating)
