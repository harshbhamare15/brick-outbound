# AI session: drafting cold emails with Claude

This is the Claude chat I used for step 2 of Brick Outbound (drafts for the 3 leads in `filtered.csv`). Step 1 (`filter.py`) is plain Python with no AI.

## Prompt 1

Write a 4-sentence cold email for each lead below. Silicon Bricks turns building drawings into 3D models, and the first render is free in 24 hours. Use the person's first name and project name. Use only these facts, don't invent anything. The last sentence asks for one drawing.

ABC Developers, Rahul S, Project Head, 200-unit complex Whitefield
XYZ Constructions, Meena K, Director, Mall expansion Koramangala
Green Nest Homes, Sneha P, Founder, 150-unit launch Hebbal

## First drafts (Claude)

**Rahul S, ABC Developers**
Hi Rahul, I'm writing from Silicon Bricks about your 200-unit complex in Whitefield. We turn building drawings into 3D models. Your first render is free, and we deliver it within 24 hours. Could you send me one drawing from the project so we can start?

**Meena K, XYZ Constructions**
Hi Meena, I'm reaching out from Silicon Bricks about the Mall expansion in Koramangala. We turn building drawings into 3D models. The first render is free, and you'd have it in 24 hours. Could you send me one drawing from the expansion so I can get it started?

**Sneha P, Green Nest Homes**
Hi Sneha, I'm contacting you from Silicon Bricks about the 150-unit launch in Hebbal. We turn building drawings into 3D models. Your first render is free and arrives within 24 hours. Could you send me one drawing from the launch so we can begin?

## My review

Each email has 4 sentences and no invented facts, but the middle sentences are almost identical across all three, so they read like a template. They also had no subject lines.

## Prompt 2

Rewrite these three cold emails. Keep each to exactly 4 sentences and use only the facts given (no invented details about the person or company). Make them clearly different from each other: vary the opening line, put their project in the first sentence, and vary the wording of the offer. Keep the ask as one drawing. Add a short subject line for each (under 7 words, mention the project).

## Rewritten drafts (Claude)

**Rahul S, ABC Developers**
Subject: 3D render for Whitefield complex
Rahul, a quick note about your 200-unit complex in Whitefield. Silicon Bricks converts building drawings into 3D models. We'll do the first render at no cost and have it back to you within 24 hours. Could you send me one drawing from the complex?

**Meena K, XYZ Constructions**
Subject: Koramangala mall expansion in 3D
Hello Meena, could your Mall expansion in Koramangala be seen in 3D within a day? At Silicon Bricks, we build 3D models from building drawings. The first render costs nothing, and 24 hours is all it takes. Would you share one drawing from the expansion so we can show you?

**Sneha P, Green Nest Homes**
Subject: Hebbal 150-unit launch, in 3D
Hi Sneha, the 150-unit launch in Hebbal is the reason I'm writing. Silicon Bricks takes building drawings and returns 3D models. The first render is on us, ready within 24 hours of getting your drawing. Could you send me one drawing from the launch?

## What I changed by hand

I read every draft and checked: exactly 4 sentences, project names correct, no invented details. Then I edited the wording myself, for example Sneha's opening line, which read awkwardly. Final versions are in `drafts.txt`. Nothing is sent automatically.
