import pandas as pd
import anthropic

MODEL = "claude-sonnet-5-5"

# Reads your key from the ANTHROPIC_API_KEY environment variable
client = anthropic.Anthropic()

SYSTEM = """You write short cold emails for Silicon Bricks.
Silicon Bricks turns building drawings into 3D models. The first render is free and delivered within 24 hours.

Rules:
- Write exactly 4 sentences, plain text, no subject line, no sign-off, no bullet points.
- Address the person by first name and mention their project by name.
- Use only the facts you are given. Do not invent details about the person, their company or their project.
- Sentence 4 must ask for one simple next step (for example, sending one drawing).
- Output only the email body."""


def write_email(row):
    prompt = (
        f"Person: {row['person']}\n"
        f"Title: {row['title']}\n"
        f"Company: {row['company']}\n"
        f"Project: {row['project']}"
    )
    response = client.messages.create(
        model=MODEL,
        max_tokens=300,
        system=SYSTEM,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.content[0].text.strip()


df = pd.read_csv("filtered.csv")
drafts = []

for i, row in df.iterrows():
    try:
        drafts.append(write_email(row))
        print(f"Drafted {i + 1}/{len(df)}: {row['person']}")
    except Exception as e:
        drafts.append("")
        print(f"FAILED {i + 1}/{len(df)} ({row['person']}): {e}")

df["draft_email"] = drafts
df.to_csv("drafts.csv", index=False)
print("Saved to drafts.csv. Nothing was sent.")