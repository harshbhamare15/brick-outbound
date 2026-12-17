# Brick Outbound

A small outbound tool for Silicon Bricks. It filters a lead list with a simple rule (no AI) and uses Claude to draft short cold emails. Nothing is sent automatically.

## How it works

1. **Filter (plain Python, no AI):** `filter.py` reads `leads.csv`, removes duplicate rows, and keeps only people whose title contains Director, Head or Founder. Output: `filtered.csv`.
2. **Draft (Claude):** the filtered leads were given to Claude in chat to write 4-sentence cold emails using only the facts provided. The first drafts read like a template, so I asked for a rewrite with different openings and offers, then edited by hand. Output: `drafts.txt`.
3. **Review:** every draft is read and checked by me before use. No sending code exists in this repo.

## Files

- `leads.csv`: sample leads (5 rows, includes one duplicate and one intern)
- `filter.py`: the filter rule
- `filtered.csv`: the filtered result (3 leads)
- `drafts.txt`: final email drafts
- `draft_emails.py`: version of step 2 that calls the Anthropic API. Not run, as I had no API credits. The drafts above were made in Claude chat instead.

## Run

    python filter.py

The leads are sample data for practice.
