# Staff IT Skills Matrix Template

A simple, sample-only template for mapping a small team's IT skills:
which skills matter, who can cover each one, and where training or
backup cover is needed.

![Sample / Demo diagram](docs/diagram.png)

## What this is

- A CSV tracker (`staff-it-skills-matrix-template.csv`) with sample rows only.
- A short guide in `docs/skills-matrix-guide.md`.
- A starter Python script that summarises the tracker by skill area,
  level, and cover status.

## How to use

1. Copy the CSV and replace the sample rows with your own skills and roles.
2. Keep one row per person-and-skill pairing, using role labels rather
   than real names if you share the file.
3. Run the summary script:

   ```bash
   python3 scripts/skills-summary.py staff-it-skills-matrix-template.csv
   ```

## Sample / demo note

This is a starter learning template with invented sample data only.
It contains no real company data, no real employee records, and makes
no claim of production use. Scripts here are starter learning templates,
not production tools.

## License

MIT — see `LICENSE`.
