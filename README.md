# Python Practice

Learning Python fundamentals through small, real projects instead of just course videos/quizzes.

## Structure

```
python-practice/
├── Hello.py
├── groceries.py
├── groceries.txt
├── contacts.py
└── nail-salon-turn-check/
    ├── main.py
    ├── models.py
    ├── test_models.py
    ├── workers.txt
    └── ticket_log.txt      (not committed — see below)
```

---

## `Hello.py`
First test file — confirms Python and VS Code are set up correctly and running.

---

## `groceries.py`
A command-line grocery list manager. Built to practice dictionaries, loops, functions, file I/O, and error handling.

**Features:**
- Add items with a name and quantity
- View the current list
- Delete an item
- Clear the entire list
- Saves automatically to `groceries.txt` so data persists between runs

**How to run:**
```bash
python groceries.py
```
Then follow the menu prompts: `add`, `view`, `delete`, `clear`, or `exit`.

### `groceries.txt`
Auto-generated data file storing the saved grocery list. Created automatically the first time you run `groceries.py` and add an item.

---

## `contacts.py`
A command-line contact book. Built to learn classes and OOP fundamentals — became the stepping stone toward the nail salon system below.

**Features:**
- `Contact` class storing name, phone, and email
- Add a new contact
- View all saved contacts

**How to run:**
```bash
python contacts.py
```

---

## `nail-salon-turn-check/`

A command-line tool that tracks technician "turns" at a nail salon based on real salon rules — service type, price, and walk-in vs. appointment status.

### The problem it solves
At the salon, workers get credited "turns" based on services performed, in order of arrival. Turn value depends on price and service type, and appointments count differently than walk-ins. Tracking this by hand is slow and error-prone — this automates the math.

### Turn rules

**Mani/Pedi:**
- $40+ → 1 full turn
- $20–39 → 0.5 turn

**Wax** (combined total per worker per ticket):
- $40+ → 1 full turn
- $20–39 → 0.5 turn
- Under $20 → no turn, just logged

**Appointments:** whatever the walk-in turn value would be, appointments count as half that. Appointment status is set per service, since one ticket can mix walk-in and appointment services across different workers.

### Files

**`models.py`** — the data layer, three classes:
- `Worker` — name and running turn total
- `Service` — service type, price, assigned worker, appointment status
- `Ticket` — holds a list of services for one customer visit; `calculate_turns()` applies all turn rules and updates each assigned worker's total directly

**`main.py`** — the program logic, imports the classes from `models.py`:
- `load_workers()` / `view_workers()` — loads the staff roster from `workers.txt`, displays current turn totals
- `create_ticket()` — interactive prompt to build a ticket service by service, with input validation (rejects unknown service types, unmatched worker names, and non-numeric prices via regex)
- `log_ticket()` — appends the completed ticket to `ticket_log.txt`
- Menu loop: new ticket / view workers / exit

**`test_models.py`** — pytest suite covering `calculate_turns()`, the most complex logic in the app (mani/pedi thresholds, combined wax totals, appointment halving). Run with:
```bash
.venv\Scripts\python.exe -m pytest
```

**`workers.txt`** — list of staff names, one per line. Turn totals reset to 0 every time the program runs (tracked per day, not persisted).

**`ticket_log.txt`** — auto-generated running history of every completed ticket. **Not committed to GitHub** — contains real service/pricing data, kept local-only via `.gitignore`.

**`.venv/`** — virtual environment (managed with `uv`), not committed. Recreate with:
```bash
uv venv
uv pip install pytest
```

**How to run the app:**
```bash
cd nail-salon-turn-check
python main.py
```

---

## What I learned

**Fundamentals (Hello.py, groceries.py):**
- Dictionaries and dictionary methods
- Loops (`for`, `while`) and conditionals
- Writing and calling functions
- Reading/writing files with `open()` and `with`
- Basic error handling with `try`/`except`

**OOP (contacts.py, nail-salon-turn-check):**
- Classes, objects, and `self`
- Object composition — a `Ticket` holding a list of `Service` objects, each linked to a `Worker`
- Multi-tier conditional logic tied to real business rules
- Aggregating values across a loop using dictionaries (per-worker wax totals)

**Software engineering practices (nail-salon-turn-check):**
- Splitting a program into modules (`models.py` vs `main.py`) using `import`
- Input validation with regex (`re.match`)
- Writing automated tests with pytest — including catching a real bug (wax turns double-counting) that manual testing had missed
- Setting up a virtual environment and troubleshooting a real Windows/PATH/package-manager issue independently
- Structuring a program around real-world requirements gathered through actual back-and-forth, not a fixed spec

## Status
`nail-salon-turn-check` is a working prototype — currently manual entry only. Planned next steps: syncing with the salon's POS system if it supports data export, and a proper priority queue for walk-in ordering.
