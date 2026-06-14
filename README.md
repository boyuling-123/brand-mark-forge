# Brand Mark Forge

Brand Mark Forge is a Codex skill for turning brand briefs into structured logo concepts, visual directions, and vector-friendly image prompts.

## What It Does

- Extracts brand name, language, audience, personality, symbols, constraints, and usage context.
- Produces three distinct logo directions with concept logic and production prompts.
- Adds quality checks for scalability, monochrome use, legibility, and wordmark accuracy.

## Use When

- You need logo concepts for a new product, company, app, event, or campaign.
- You want prompt-ready flat vector logo directions.
- You need a clean creative brief before hiring a designer or generating visual drafts.

## Install

Copy this folder into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R brand-mark-forge ~/.codex/skills/
```

Then invoke it as `$brand-mark-forge`.

## Example

```text
Use $brand-mark-forge to design logo concepts for SENYAN, a sustainable oral-care brand. Keywords: bamboo, mineral salt, fresh breath, clean, trustworthy, lightly premium.
```

## Important Notes

- Generated wordmarks must be manually checked for text accuracy.
- Final commercial use should include vector cleanup and trademark review.
- The skill does not claim trademark availability.

## Validate

```bash
python3 scripts/validate_skill.py
```

## License

MIT
