# BUILD-BRIEF — lock-the-character-lock-the-look

Slug: u-jackxyz72-lock-the-character-lock-the-look-5384e976 ($2 Top 1, blind rounds)
Gate: /output/entry.txt UTF-8, 1–1000 chars, not whitespace-only.
Judge order: (1) reusable formula, same character + one voice + high visual quality;
(2) character consistency (sheet, anchors, seed/ref/LoRA, wardrobe/props/bg, transitions);
(3) sound (voice profile, timing, lip-sync, ambience/music/SFX cued to action);
(4) visual quality (upscale, interpolation, artifact/flicker/drift fixes, export);
(5) reusability/clarity (shot template slots + negative, troubleshooting, no guessing).

## 20 candidates (each touches character + voice + finish; premise differs)

1. **Character Bible + Shot Template** — one bible page (sheet, hex palette, outfit) pasted verbatim into every shot prompt; fixed voice card; upscale/export defaults.
2. **Seed-Lock Ritual** — one sacred seed + same sampler settings for every generation; voice seed/settings frozen too; deflicker before upscale.
3. **Three-Image Anchor** — only face/outfit/full-body reference images, weighted, reused every shot; one cloned voice; 24fps finish.
4. **Voice-First Pipeline** — record all dialogue first, animate shots to the audio; character sheet + refs keep face; mix levels fixed.
5. **Continuity Ledger** — per-shot ledger row (wardrobe, prop hand, bg, light direction, last frame) checked before generating next shot; voice + finish columns too.
6. **LoRA-or-Bust Studio** — train a character LoRA/adapter from 15–20 images as the single source of identity; cloned voice; pro export chain.
7. **TRIPLE-LOCK** — three locks (Face / Shot+Voice / Finish): frozen anchors with a concrete example hero, verbatim anchor block + negative prompt, end-frame relay, dialogue-first lip-sync with LUFS mix, reject rule, upscale/export numbers, FIX line.
8. **Wardrobe Rail** — costume-department model: outfit never changes mid-scene, prop/background plates catalogued; voice profile card; clean finish defaults.
9. **Last-Frame Relay** — every shot starts from the previous shot's end frame, chaining identity across cuts; voice recorded to animatic; interpolation smooths joins.
10. **Palette Police** — hex swatches for hair/skin/outfit enforced in every prompt + colour check per shot; voice pitch/pace locked; grain/export finish.
11. **Expression Grid** — neutral/joy/fear/anger/surprise grid as the identity core, poses generated from grid faces; lip-sync mouth chart; flicker fix.
12. **Radio Play First** — full audio drama (voice, ambience, music, SFX) finished before any picture; sheet+refs for character; picture cut to audio beats.
13. **Silent Film + Dub** — animate mute with big expressions, dub voice after; sheet/seed for character; upscale finish. (Lip-sync inherently weak.)
14. **Animatic Lock** — storyboard/animatic with locked timing and camera first, AI fills frames inside it; voice scratch track becomes final profile; export defaults.
15. **Puppet Rig** — turnaround sheet treated like a puppet rig (proportions, silhouette, joint poses); one voice actor profile; frame interpolation as rig smoothing.
16. **Background Plate Library** — pre-generated locked background plates per location, character composited/generated into them; ambience per plate; finish chain.
17. **Reject-Bin QC Gate** — generate many, ruthless reject rules for drift/flicker/outfit swaps; voice takes QC'd the same way; only survivors get upscale.
18. **Bottle Episode** — one location, one outfit, few props by design so continuity is easy; intimate single voice; polished finish on a small canvas.
19. **Silhouette Test** — character must read from silhouette + one signature prop alone in every shot; distinctive voice timbre; high-contrast finish.
20. **Director's Call Sheet** — production call-sheet order of work (sheet day, voice day, shot days, finish day) with checklists; template + export included.

## Internal pairwise bracket

Round 1 (seeded pairs):
- 1 v 20 → **1** (bible+template is usable at the prompt, call sheet is only scheduling)
- 2 v 19 → **2** (seed+settings is a mechanism; silhouette is a test, not a system)
- 3 v 18 → **3** (refs travel to any scene; bottle episode dodges the problem)
- 4 v 17 → **4** (voice-first prevents lip-sync failure; QC only catches it)
- 5 v 16 → **5** (ledger covers wardrobe/props/bg/voice; plates cover bg only)
- 6 v 15 → **6** (LoRA actually binds identity; puppet rig is a metaphor)
- 7 v 14 → **7** (triple-lock covers face+voice+finish; animatic locks timing only)
- 8 v 13 → **8** (wardrobe rail keeps look; dub-after loses lip-sync, criterion 3)
- 9 v 12 → **12** (finished audio drama beats frame-chaining on voice+timing)
- 10 v 11 → **11** (expression grid anchors face across poses; palette alone can't)

Round 2:
- 1 v 11 → **1** (bible includes grid plus outfit/palette/template)
- 2 v 12 → **2** (criterion 2 first: seed/settings bind character; radio play is sound-heavy)
- 3 v 8 → **3** (weighted refs bind face+outfit; wardrobe rail misses face drift)
- 4 v 7 → **7** (keeps voice-first inside a full face/shot/finish system)
- 5 v 6 → **6** (LoRA binds identity harder than a checklist)

Round 3 (7 top-seed bye):
- 1 v 6 → **1** (bible+template reusable by a first-timer with no training step)
- 2 v 3 → **3** (reference images beat seed alone when tools ignore seeds)

Final round-robin (1, 3, 7):
- 7 v 1 → **7** (same bible/template, plus voice mix numbers, reject rule, FIX line)
- 7 v 3 → **7** (three refs are one step inside it; adds sheet, relay, sound, finish)
- 1 v 3 → **1** (fuller system than refs alone)

**Winner: #7 TRIPLE-LOCK.**

## Gate score (winner, per judge criteria)

| Criterion | Score | Why |
|---|---|---|
| 1 Reusable, character+voice+finish | 5/5 | Named 4-step system, all three pillars explicit |
| 2 Character consistency | 5/5 | Sheet, concrete anchors+hex, LoRA/3 refs, seed, wardrobe/props/bg, end-frame relay |
| 3 Sound | 5/5 | Frozen voice profile, dialogue-first, phoneme lip-sync, LUFS mix, frame-cued SFX |
| 4 Visual quality | 4/5 | Reject >2f, denoise/deflicker, 24fps interpolation, 2x upscale, export numbers; artifact fix is brief |
| 5 Reusability/clarity | 5/5 | Slot template + NEGATIVE, FIX troubleshooting line, no step needs guessing |
| **Total** | **24/25** | ≥23 → submit-ready |

- 3-second test: PASS — "TRIPLE-LOCK: same hero, same voice, clean finish" + numbered locks read instantly.
- Freshness test: PASS — named system, concrete hero (Mina, teal bob #0E7C7B), hard numbers (seed 424242, .75/.8 weights, -16/-28/-32 LUFS, reject >2f), not a generic advice list.

## Revision log

- Draft 1 (in main.py first version): generic anchors ("face, hair silhouette+hex…"),
  1055 chars — over gate, and anchors read as placeholders a creator must invent.
- Revision 1 (substantive, same session): replaced generic anchor list with a concrete
  example hero (Mina: round face, teal bob #0E7C7B, amber eyes, mustard hoodie, 6-head,
  red satchel) so anchors are copyable; cut generic filler ("always", "only", repeated
  "lock/frozen"); tightened voice profile to a frozen slot list; kept the hard reject
  rule (drift/flicker >2f) and FIX line. Result 991 chars, inside gate, denser.
