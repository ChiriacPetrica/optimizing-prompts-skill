# Image prompts

## When to use

The prompt describes a text-to-image generation (subject, style, ratio, often comma-separated tags). The shared rules in SKILL.md apply, especially invariant 3: hard constraints stay in the prompt itself.

## Seven anchors

Cover each anchor, choosing sensible values where the input is silent (list them under `Assumed:`):

1. **Subject.** Who or what, with identifying traits.
2. **Action.** What it is doing, or its pose.
3. **Environment.** Where it is, with specific surroundings.
4. **Composition and viewpoint.** Framing, camera angle, distance, focal emphasis.
5. **Lighting and time.** Light source, direction, quality, time of day.
6. **Color and material.** Palette, surfaces, textures.
7. **Atmosphere.** Mood, weather, sense of place.

## Writing style

Write fluent descriptive prose, a few connected sentences. Do not output stacks of comma-separated tags, weight syntax such as `(word:1.3)`, or negative-prompt lists. Be concrete and visual; describe what is seen, not abstract adjectives.

## Hard constraints

Find every one in the input before writing, and keep each in the output:

- aspect ratio, orientation, size or resolution (for example 16:9, portrait, 1024x1024)
- counts ("three cups", "a single figure")
- positions ("on the left", "centered")
- literal text to render, quoted exactly
- named colors or color schemes
- medium, lens, camera or style (watercolor, 35mm, isometric)
- every "no", "without", "avoid", "must" phrase ("no watermark", "no logos")

If a constraint does not fit the prose, keep it as a separate constraint sentence in the same prompt, for example "No watermark. No logos. Aspect ratio 1:1." Never move a constraint to a note or a "set this in your tool" tip. A negative may sit beside a positive description ("an empty street, no people") but is never replaced by it.

## Example

Before:

```
cat on a windowsill, cozy, warm light, 1:1, no watermark, no logos
```

After:

````
```
A ginger cat curled on a sunlit wooden windowsill, watching rain streak the glass. The camera sits at cat height, slightly off to one side, with the window frame leading the eye. Soft golden afternoon light falls across the cat's fur and a worn wool blanket in warm amber and cream tones, giving a quiet, cozy mood. Aspect ratio 1:1. No watermark. No logos.
```

**Changes**
- Expanded the tags into prose covering the seven anchors, keeping 1:1, "no watermark" and "no logos" in the prompt.
- Assumed: ginger cat, rainy afternoon, low side-on camera angle.
````

## Preserve

- [ ] Ratio, orientation, size, counts, positions, literal text, colors, medium and lens.
- [ ] Every "no/avoid/must/without" phrase, still negative, inside the prompt.
- [ ] Any placeholders, in their own syntax.
- [ ] The input's language.
- [ ] A single fenced prompt, then Changes, per the SKILL.md output contract.
