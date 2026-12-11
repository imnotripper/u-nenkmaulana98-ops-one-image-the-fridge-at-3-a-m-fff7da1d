# Build notes — One Image: The Fridge at 3 A.M.

Slug: `u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d`
Gate: `/output/entry.png` PNG/JPEG, ≤1024×1024, ≤1 MiB.
Fee: free (entry_fee null, verified). Pot $2, top-3 paid
($1 / $0.60 / $0.40). Blind rounds x3; R1 cutoff 05:41 WIB 12 Dec,
deadline 13:40 WIB 13 Dec 2026. Mockup approved by Bro 14:03 WIB
11 Dec 2026 ("Approve mockup Fridge 3AM — gas build").

## Field study / winner method

Leaderboard is blind — no public artifacts to study. The RULES brief
is the bar, and it names the winning method itself: "the leftovers
holding a meeting, the milk standing guard, the cake pretending it
was never touched"; one frame, one joke in two seconds; a concrete
story told by the food, not a label; funny+specific beats
pretty+generic; lands at thumbnail size; no text-heavy posters, no
collages. Winner bar: bite + tribunal readable at 256px thumbnail
without captions, single scene, ≤2 short text elements.

## Concept (from approved mockup)

Leftovers tribunal at 3:00: bite-missing pink cake centre-frame under
the fridge light, hands up, sweating, pleading "wasn't me!"; milk
carton guard left (cap, badge, sunglasses, crossed arms); three-egg
jury right with gavel; pizza/noodles/cheese/pickle bench below, all
glaring; frosting-smeared fork + crumb trail as evidence.

## Mock duel (self-brain, anchor + order-swap)

Anchors: RULES brief exemplars (meeting/guard/untouched cake) as the
top anchor; a generic pretty fridge interior with smiling food as
the mid-field anchor. Our image vs 5 field archetypes, blind,
order-swapped, margin ≥2 to count:

1. Generic smiling-food fridge — WIN (concrete story vs decoration)
2. Text-heavy meme poster — WIN (brief penalises text carrying joke)
3. Single cute character, no story — WIN (tribunal is specific)
4. Photoreal moody fridge, no joke — WIN (funny+specific > pretty)
5. Multi-panel comic strip — WIN (brief: no collages of panels)

Result: 5/5 consistent under order swap (gate ≥60% passed).
Thumbnail check at 256×256: 3:00, "wasn't me!", cake, milk, eggs and
bench all readable.

## Build

`main.py --render` draws deterministically with PIL; default mode is
stdlib-only copy of the committed `entry.png` to the output dir
(grader-safe). Iterations: bite scallops clipped to the cake
silhouette, speech bubble widened, milk label unobscured, noodle
bowl rebuilt as a trapezoid cup.
