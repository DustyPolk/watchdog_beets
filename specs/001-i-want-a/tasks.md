# Tasks: Automated Beets Importer

**Input**: Design documents from `/specs/001-i-want-a/`
**Prerequisites**: plan.md (required), research.md, data-model.md, quickstart.md

## Execution Flow (main)
```
1. Load plan.md from feature directory
   → If not found: ERROR "No implementation plan found"
   → Extract: tech stack, libraries, structure
2. Load optional design documents:
   → data-model.md: Extract entities → model tasks
   → contracts/: Each file → contract test task
   → research.md: Extract decisions → setup tasks
3. Generate tasks by category:
   → Setup: project init, dependencies, linting
   → Tests: contract tests, integration tests
   → Core: models, services, CLI commands
   → Integration: DB, middleware, logging
   → Polish: unit tests, performance, docs
4. Apply task rules:
   → Different files = mark [P] for parallel
   → Same file = sequential (no [P])
   → Tests before implementation (TDD)
5. Number tasks sequentially (T001, T002...)
6. Generate dependency graph
7. Create parallel execution examples
8. Validate task completeness:
   → All contracts have tests?
   → All entities have models?
   → All endpoints implemented?
9. Return: SUCCESS (tasks ready for execution)
```

## Format: `[ID] [P?] Description`
- **[P]**: Can run in parallel (different files, no dependencies)
- Include exact file paths in descriptions

## Path Conventions
- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 3.1: Setup
- [ ] T001: Create the project structure with `src` and `tests` directories, and `__init__.py` files in each subdirectory.
- [ ] T002: Create a `requirements.txt` file and add `watchdog` and `pytest`.
- [ ] T003: Create a `config.ini` file in the root directory with placeholder values.

## Phase 3.2: Tests First (TDD) ⚠️ MUST COMPLETE BEFORE 3.3
**CRITICAL: These tests MUST be written and MUST FAIL before ANY implementation**
- [ ] T004: [P] Write a failing integration test in `tests/integration/test_stability.py` to check if a file is stable.
- [ ] T005: [P] Write a failing integration test in `tests/integration/test_beets_runner.py` to check if the beets import command is called.
- [ ] T006: [P] Write a failing integration test in `tests/integration/test_cli.py` for the main CLI functionality.

## Phase 3.3: Core Implementation (ONLY after tests are failing)
- [ ] T007: [P] Create the `MonitoredFile` data model in `src/models/monitored_file.py`.
- [ ] T008: Implement the file stability check service in `src/services/stability.py` to make the test in T004 pass.
- [ ] T009: Implement the beets runner service in `src/services/beets_runner.py` to make the test in T005 pass.
- [ ] T010: Implement the main CLI script `src/cli/main.py` to make the test in T006 pass.

## Phase 3.4: Integration
- [ ] T011: Create an end-to-end test in `tests/integration/test_end_to_end.py` that simulates the entire workflow.

## Phase 3.5: Polish
- [ ] T012: [P] Add unit tests for the stability service in `tests/unit/test_stability.py`.
- [ ] T013: [P] Add unit tests for the beets runner service in `tests/unit/test_beets_runner.py`.
- [ ] T014: [P] Add structured logging to the application.
- [ ] T015: [P] Add robust error handling for file operations and beets command failures.
- [ ] T016: [P] Create a `README.md` with detailed setup and usage instructions.

## Dependencies
- T001, T002, T003 must be done first.
- T004, T005, T006 must be done before T008, T009, T010.
- T007 can be done in parallel with tests.
- T008 depends on T004.
- T009 depends on T005.
- T010 depends on T006, T008, T009.
- T011 depends on T010.
- Polish tasks (T012-T016) can be done after the core implementation.

## Parallel Example
```
# Launch T004, T005, T006, T007 together:
Task: "Write a failing integration test in tests/integration/test_stability.py"
Task: "Write a failing integration test in tests/integration/test_beets_runner.py"
Task: "Write a failing integration test in tests/integration/test_cli.py"
Task: "Create the MonitoredFile data model in src/models/monitored_file.py"
```
