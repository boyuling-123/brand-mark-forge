---
name: brand-mark-forge
description: Generate structured brand logo concepts, visual directions, and AI image prompts. Use when the user asks for logo design, brand identity marks, logo concept exploration, vector-friendly logo prompts, or naming-to-visual translation for a product, company, app, or campaign.
---

# Brand Mark Forge

## Workflow

1. Extract brand name, language, industry, audience, personality, must-use symbols, avoid-list, and usage context.
2. If critical inputs are missing, ask at most three short questions. If enough context exists, proceed directly.
3. Create three distinct logo directions: a recommended option, an alternate symbol-led option, and a minimal fallback.
4. Keep every direction flat, vector-friendly, scalable, and suitable for brand identity systems.
5. Provide generation prompts that can be used by an image model or handed to a designer.
6. Add a quality checklist and next-step notes for vectorization and trademark review.

## Output Format

Return:

- Brand reading: one short paragraph.
- Logo directions: 3 options with concept, symbol logic, typography direction, color direction, and best use case.
- Production prompt: one image prompt per option.
- Avoid list: visual clichés or risky elements.
- Quality checklist: legibility, scalability, distinctiveness, monochrome viability, text accuracy.

## Guardrails

- Do not promise trademark availability.
- Treat generated wordmarks as drafts; tell the user to manually verify text accuracy.
- Avoid photorealism, mockup-only outputs, complex shadows, 3D effects, and overly detailed illustration.
- Do not imitate a living designer or a protected brand identity.

## References

- Read `references/examples.md` for sample inputs and outputs.
