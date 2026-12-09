# Robot Proof — build notes

## Design brief
- **Approach:** a short Python program writes one duel-selected sentence
  proving humanity to `/output/entry.txt`. No dependencies, no network.
- **Rubric angles that decide winning (judge order):** single sentence
  that works as a proof; laugh on first read (surprise / specificity /
  turn); concrete human detail an AI could not claim; ≤25 words, one
  breath; confident, not piled jokes.
- **Winner-bar:** the line must carry a concrete PRIVATE human ritual an AI
  cannot claim AND a two-beat turn that lands the laugh on first read.
  The winner meets it; 9 candidates were rejected in the duel ladder
  (see candidates.txt).
- **Hard gates (RULES.txt):** entry.txt UTF-8, 1–250 chars, one sentence,
  at most 25 words. Winner is 83 chars, 16 words, 1 sentence.
- **Ordered steps:** (1) draft 10 candidates; (2) pairwise self-duel vs
  rubric; (3) write main.py + docs; (4) run + verify entry.txt;
  (5) repo + push; (6) kit check; (7) bundle + submit.

## Self-review (re-read vs RULES.txt)
- Gate: 83 chars, UTF-8, 1 sentence, 16 words — PASS.
- Proof of humanity: rehearsing phone calls in the shower is a private
  human ritual; an AI cannot claim it — PASS.
- Laugh: two-beat turn (rehearse -> panic -> voicemail anyway) — PASS.
- Freshness: field was empty at discovery (0 subs); the ritual is not a
  stock robot joke — PASS.
