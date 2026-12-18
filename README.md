# Money Basics (UAE)

**Personal-finance education with UAE and Islamic-finance layers: budgets, emergency funds, debt, compounding, index investing, fees, takaful and sukuk, and scams.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(Personal finance). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

Educational only; not financial advice and no product recommendations.

## What's inside

```
money-basics-uae/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/budgeting.md` | Budgeting |
| `references/compounding-inflation.md` | Compounding and inflation |
| `references/debt-payoff.md` | Paying off debt |
| `references/emergency-fund.md` | Emergency fund |
| `references/investing-evidence.md` | Investing: what the evidence supports |
| `references/islamic-finance.md` | Islamic finance basics (explanation, not a ruling) |
| `references/scams.md` | Scams and how to check |
| `references/sources.md` | Sources |
| `references/uae-specifics-volatile.md` | UAE personal-finance facts — VOLATILE (checked December 2026; verify before relying) |

| Script | What it does |
|---|---|
| `scripts/compound.py` | Compound growth with optional monthly contributions and an inflation-adjusted result. |
| `scripts/debt_payoff.py` | Months and total interest to clear several debts: avalanche vs snowball, with a fixed monthly budget. |
| `scripts/fee_drag.py` | Compare ending values under two annual fee levels to show the cost of fees. |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/money-basics-uae ~/.claude/skills/money-basics-uae
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/money-basics-uae .claude/skills/money-basics-uae
```

**Claude.ai / Claude desktop app**: download [`dist/money-basics-uae.skill`](dist/money-basics-uae.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> How big should my emergency fund be?

> Avalanche or snowball for my two debts?

> How much do fund fees really cost over 30 years?

> How does Sharia screening of shares work?

> Is this 'guaranteed 2% a day' app a scam?

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 SaifMHAlrefay
