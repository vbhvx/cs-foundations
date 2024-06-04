<!-- senior-loop -->
# CS-Foundations
A production-grade laboratory implementing foundational computer science abstractions, low-level concurrency primitives, operating systems scheduling, networking protocols, database storage engines, and distributed consensus algorithms.

## Stack
Python, pytest

## Check your work
```bash
make test   # pytest tests/ -v
```

## Layout
- `benchmarks/`
- `compilers/`
- `concurrency/`
- `databases/`
- `distributed/`
- `foundations/`
- `networking/`
- `os_internals/`
- `scripts/`
- `storage/`
- `tests/`

## Rules
- Before writing code, explain your plan in plain English and wait for my OK.
- Make small changes: one slice a user can do end to end, readable in about two minutes.
- Never delete or rewrite files I did not mention.
- No new libraries, and no changes to stored data shapes, without asking.
- If the same bug survives two fixes, stop and tell me what you learned so I can restart clean.
- In your summary, point me to every changed line that touches money, deletes or reshapes data, controls access, or sends data outside the app.

## Done means
Tests pass, and I have run it and seen the output myself.
