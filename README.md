# Branching and Merge Conflict Demo

This project was created to satisfy the exact workflow requirements:
- Use branches: `main`, `developer1`, `developer2`
- Build a brand-new project containing **5 functions**
- Perform commits on each branch in order
- Create a guaranteed merge conflict
- Resolve conflicts by keeping the **latest change only**
- Push `main`, `developer1`, and `developer2` to GitHub

## Project Structure
- `src/calculator.py` contains the 5 required functions:
1. `add(a, b)`
2. `subtract(a, b)`
3. `multiply(a, b)`
4. `divide(a, b)`
5. `power(a, b)`

## Branch and Commit Flow

### 1) Main branch setup
- Initialized local Git repository with `main` as default branch.
- Added project files and made first commit on `main`.

Commit:
- `8ec415d` - Initial commit on main with 5-function project

### 2) Developer1 branch (created from main)
- Created branch: `developer1`
- Updated `divide()` logic and output text.
- Made second commit on `developer1`.

Commit:
- `6403a72` - Second commit on developer1 with updated divide logic

### 3) Developer2 branch (created from main)
- Switched back to `main` and created branch: `developer2`
- Updated the same `divide()` section with different logic from developer1 to force conflict later.
- Made third commit on `developer2`.

Commit:
- `0020d00` - Third commit on developer2 with latest divide logic

## Merging Sequence (as required)

### 1) Merge `developer1` into `main`
- Performed first merge from `developer1` to `main`.

### 2) Merge `developer2` into `main`
- Performed second merge from `developer2` to `main`.
- Conflict occurred in `src/calculator.py` (expected and required).

### Conflict Resolution Rule Applied
- Resolved merge conflict by keeping **latest changes only** from `developer2`.
- Final merge commit created on `main`.

Merge commit:
- `6444984` - Merge developer2 into main and keep latest developer2 changes

## Required Mapping Confirmation

### Creation Mapping
- `main` -> `developer1`
- `main` -> `developer2`

### Merging Mapping
- `developer1` -> `main`
- `developer2` -> `main`

## GitHub Remote Setup and Push
If remote is not configured yet:

```bash
git remote add origin <YOUR_GITHUB_REPO_URL>
```

Push all required branches:

```bash
git push -u origin main
git push -u origin developer1
git push -u origin developer2
```

## Verification Commands
Use these commands to verify branch graph and status:

```bash
git log --oneline --graph --decorate --all
git branch -a
git status
```

## Notes
- Merge conflict was intentionally created and resolved according to requirement.
- Final code in `main` keeps the latest (`developer2`) conflict section.

