# Python Practice

Learning Python fundamentals through small, real projects instead of just course videos/quizzes.

## Files

### `Hello.py`
First test file — confirms Python and VS Code are set up correctly and running.

### `groceries.py`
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
Auto-generated data file — stores the saved grocery list. Created automatically the first time you run `groceries.py` and add an item. Don't need to edit this by hand.

## What I learned
- Dictionaries and dictionary methods
- Loops (`for`, `while`) and conditionals
- Writing and calling functions
- Reading/writing files with `open()` and `with`
- Basic error handling with `try`/`except`
# Nail Salon Turn Check System

A command-line tool that tracks technician "turns" at a nail salon based on real salon rules — service type, price, and walk-in vs. appointment status.

## The problem it solves

At the salon, workers get credited "turns" based on services performed, in order of arrival. Turn value depends on price and service type, and appointments count differently than walk-ins. Tracking this by hand is slow and error-prone — this automates the math.

## Turn rules

**Mani/Pedi:**
- $40+ → 1 full turn
- $20–39 → 0.5 turn

**Wax** (combined total per worker per ticket):
- $40+ → 1 full turn
- $20–39 → 0.5 turn
- Under $20 → no turn, just logged

**Appointments:** whatever the walk-in turn value would be, appointments count as half that. Appointment status is set per service, since one ticket can mix walk-in and appointment services across different workers.

## Files

### `main.py`
The full program — classes and logic:
- `Worker` — name and running turn total
- `Service` — service type, price, assigned worker, appointment status
- `Ticket` — holds a list of services for one customer visit, calculates turns per worker
- `create_ticket()` — interactive prompt to build a ticket service by service
- `calculate_turns()` — applies all turn rules and updates each worker's total
- `log_ticket()` — appends the completed ticket to the log file
- Menu loop: new ticket / view workers / exit

### `workers.txt`
List of staff names, one per line. Turn totals reset to 0 every time the program runs (turns are tracked per day, not persisted).

### `ticket_log.txt`
Auto-generated running history of every completed ticket — service type, price, worker, and appointment status per line. Not manually edited.

**How to run:**
```bash
python main.py
```

## What I learned
- Classes and object relationships (a `Ticket` holding a list of `Service` objects, each linked to a `Worker`)
- Multi-tier conditional logic tied to real business rules
- Aggregating values across a loop using dictionaries (per-worker wax totals)
- Structuring a program around real-world requirements gathered through actual back-and-forth, not a fixed spec

## Status
Prototype — currently manual entry only. Planned next steps: syncing with the salon's POS system if it supports data export, and a proper priority queue for walk-in ordering.
