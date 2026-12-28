# Asset Sheets — Locked References

These four reference images are the **continuity anchors**. Load the relevant one(s) into Seedance
as image references for every shot they appear in, so the character/vehicle/set/location stay
identical. When a shot uses a storyboard frame as its start image, the reference sheets reinforce
consistency for anything the start frame doesn't fully define.

> Continuity rule: if a subject appears in 2+ shots, it MUST be driven by its reference sheet.

---

## CHAR — "JORDAN" (the child)
`assets/CHAR_jordan_child.png` — front / side / sleeping poses.
- ~7 years old, short tousled brown hair, soft **light-blue pajamas**.
- Ordinary, sympathetic, innocent. Reads gender-neutral by design.
- Appears in: Shot 2 (asleep), Shot 4 (waking, unsettled).
- **Prompt tag:** *"JORDAN, a 7-year-old child with short brown hair in light-blue pajamas
  (see reference)"*

## VEH — Police Helicopter "N951CP"
`assets/VEH_helicopter_N951CP.png` — side / front / three-quarter aerial.
- Light police helicopter, **dark navy-blue and white** livery, belly **searchlight** pod,
  white **"POLICE"** marking, tail registration **N951CP** (real CPD tail; N952CP is the sister
  ship and can be swapped in for variety).
- Appears in: Shots 3, 5, 6, 7 (and implied by light/shadow in Shot 4).
- **Continuity risk:** helicopters morph badly in video-gen. Always attach this sheet and keep
  the airframe motion simple (banking, hovering, passing) — never a hard shape change mid-clip.
- **Prompt tag:** *"a dark navy-and-white police helicopter with a belly searchlight and 'POLICE'
  markings, tail number N951CP (see reference)"*

## SET — Jordan's Bedroom
`assets/SET_bedroom.png` — wide + window + lamp insets.
- Single bed, **blue blanket**, wooden nightstand + warm lamp, window with sheer curtains +
  blinds, **rocket-ship poster**, toy shelf. Cozy = safety.
- Appears in: Shot 2 (calm), Shot 4 (invaded — same room, hostile lighting).
- The room's transformation (warm+still → cold+thrashing) is the emotional core. Same set, two
  lighting states.
- **Prompt tag:** *"a cozy child's suburban bedroom with a blue blanket, bedside lamp, blinds, and
  a rocket-ship poster (see reference)"*

## LOC — House & Street
`assets/LOC_house_street.png` — establishing + facade inset.
- Modest two-story Cleveland home at blue-hour dusk, warm porch light, **child's bike** in the
  driveway, tree-lined street.
- Appears in: Shot 1 (establishing), and as the rooftops in Shots 5 & 7.
- **Prompt tag:** *"a modest two-story Cleveland suburban house at dusk, warm porch light, a
  child's bike in the driveway (see reference)"*

---

## Consistency checklist before you generate
- [ ] Helicopter shots all reference `VEH_helicopter_N951CP.png`
- [ ] Both bedroom shots reference `SET_bedroom.png` (only the lighting/energy changes)
- [ ] Jordan shots reference `CHAR_jordan_child.png`
- [ ] Grade matches `01_STYLE_GUIDE.md` (cold blue + warm practicals)
- [ ] No on-screen text except the final URL card
