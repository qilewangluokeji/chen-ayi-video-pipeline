# Chen Ayi AI Video Pipeline

A small, practical pipeline for producing consistent short vertical videos for older viewers on WeChat Channels — built by Qi (陈阿姨说家常).

The channel publishes 1–2 videos a day, 30–45 seconds each, in 9:16 vertical (720×1280, 4 × ~10s silent clips + a fixed voiceover). 25 videos published so far. The pipeline locks the persona, the format, and the publishing checklist so every video stays consistent, and uses real watch data to pick the next topic.

## What this repo does

- `chen_ayi_pipeline.py` — the checklist as code:
  - counts a title and rejects it if it is over 16 characters (including punctuation)
  - builds the tag set, always ending with `#陈阿姨说家常`
  - validates a 4-clip script: one clear movement / one line per clip, movement starts in the first second, voiceover fits the clip length
  - validates the publishing checklist: AI-generated label, original declaration, no treatment / cure claims, no doctor / expert wording
- `docs/workflow.md` — the locked identity, format, and voice (Chinese)
- `docs/data-notes.md` — what the data actually showed (no cherry-picking)

## What the data showed

From the 14-video export on 2026-12-04 (6,233 plays):

- Cooking holds viewers best: 32.31% weighted completion, 25.09s average watch — about 2.7× the retention of exercise videos. Best single video: tofu steamed egg, 36.38% completion, 701 plays.
- Exercise converts better: all 6 follows, 15 shares and 30 likes in that export came from exercise videos.
- Empathy / family videos are now the main line for growth; exercise and cooking are supporting lines. One-line, one-shot empathy scripts (e.g. “出门三回头”, “妈不舒服为啥不爱跟你说”) are the current test.

So the pipeline does not just generate videos — it picks the next topic from completion rate and follow rate, not from plays alone.

## Why Grok for Builders

I build with AI every day: script → silent clips → fixed voiceover → edit → publish → read the data → pick the next topic. I want to build the next step of this pipeline with Grok — script drafting and topic selection with the Grok API, and Grok Build for the tooling around it — and I want early access and a direct line to the team while I do it.

## Run it

```bash
python3 chen_ayi_pipeline.py --title "金窝银窝，不如老窝" --check
python3 chen_ayi_pipeline.py --demo
```

No dependencies, Python 3.10+.

## Publishing rules (locked)

- 9:16 vertical, 720×1280, 4 clips × ~10s, silent clips + one fixed voiceover
- Title ≤ 16 characters, in the viewer's own words (“疼、紧、费劲、没劲儿”)
- Tags: 3–5, last one always `#陈阿姨说家常`; never `#治疗 #医生 #根治`
- Food: nutrition composition and method only, no efficacy / treatment claims
- Exercise: movement and general care only, no treatment / cure claims
- Always tick AI-generated content and original declaration before publishing
