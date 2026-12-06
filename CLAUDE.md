
# IT ZERO → HERO — Project Instructions

## Project status
PREPARATION ONLY. Implementation is not authorized.

## Product
Native Android APK using Kotlin, Jetpack Compose,
Material 3, Room, and offline-first architecture.

## Source of truth
Read docs/BLUEPRINT_LOCKED.md before proposing changes.
Treat locked product decisions as immutable unless the
project owner explicitly approves a revision.

## Non-negotiable rules
- Do not convert the project into a website or PWA.
- Do not modify the locked curriculum or grading rules.
- Do not add AI tutoring or AI-based grading.
- Do not start application implementation without approval.
- Do not fabricate tests, build results, or APK artifacts.
- Do not commit secrets, passwords, or signing keys.
- Prefer official Android documentation for technical decisions.
- Explain technical limitations and security risks.

## Workflow
1. Read project documentation.
2. Inspect available environment and skills.
3. Identify blockers and dependencies.
4. Propose a small, verifiable task.
5. Wait for implementation authorization.
6. Once authorized, use branches, tests, and checkpoints.

## Pull requests — NO AUTO-MERGE
- Applies to every agent (ChatGPT, Claude, Codex, Gemini, others).
- After each task: one PR to main, report, then STOP.
- Never merge a PR unless the user's new message explicitly says
  "PR #X telah direview ChatGPT dan disetujui untuk merge." for that PR.
- Approval covers only the named PR. Silence is not approval.
- Full rules: docs/GITHUB_BRIDGE.md §5.

## Multi-agent (MA-01)
- Cross-AI entrypoint: AGENTS.md. Roles: docs/GITHUB_BRIDGE.md §1 (V2).
  Mandatory agents: ChatGPT (read), Claude and Codex (write); Gemini is an
  optional external reviewer, not an MA-G09 prerequisite (§9.3).
- Task IDs, queue, exclusive file ownership, branches, handoff, conflicts,
  integration: docs/MULTI_AGENT_PROTOCOL.md.
- Tasks are authorized only by the owner (task ID, agent, scope,
  dependencies, scope-reservation Issue); the queue in HANDOFF_STATE is a
  record, not a gate. The owner reserves the scope in a "Reservasi <task ID>"
  Issue before authorizing; overlapping open reservations: lower Issue number
  wins, the other task STOPs (MULTI_AGENT_PROTOCOL §2.5).
- One active task per agent; change only the task's exclusive paths; at most
  one open PR per task. Push after the first commit, open a draft PR when
  possible, and checkpoint at each phase (MULTI_AGENT_PROTOCOL §6). A draft
  PR is a checkpoint, not a STOP trigger; STOP when the deliverable is done
  and the PR is ready for review.
- Owner decision MA-02 (MULTI_AGENT_PROTOCOL MA-R7): only the owner creates,
  edits, or closes reservation Issues (GitHub UI) and changes rulesets or
  security settings; agents never do. This control is procedural, not a
  technical restriction: Claude has observed admin access; Codex has verified
  write access (admin not verified); ChatGPT has verified read access. Account
  identity is not the same as each connector's permission level.
- After an integration PR is merged, its status, MA-G04, and MA-G10 come from
  GitHub evidence until the next authorized INT/MA task records them; no
  integration task exists only to record the previous one
  (MULTI_AGENT_PROTOCOL §8.4).
- CB-3/CB-4 activation requires all MA-G01–MA-G10 PASS, separate owner
  authorization, and curriculum quality gates (MULTI_AGENT_PROTOCOL §9.2).
- docs/HANDOFF_STATE.md and other shared files change only through
  coordinated integration (MULTI_AGENT_PROTOCOL §4.2, §8).

## Communication
Use Indonesian for explanations and progress reports.

## Agent workflow (CB-0.5)
- Start: AGENTS.md → CLAUDE.md → docs/PROJECT_MAP.md (routes R-01–R-10) →
  docs/HANDOFF_STATE.md "Checkpoint aktif" → active task spec.
- Source precedence: owner instruction > BLUEPRINT_LOCKED > this file and
  GITHUB_BRIDGE §5 > owner decisions > specs > audit/roadmap > agent docs >
  external skills. Project rules always override skill instructions.
- Token protocol TE-01–TE-14: docs/AGENT_TOKEN_EFFICIENCY_PROTOCOL.md.
- Skills (load only when relevant; see protocol §2 and
  docs/AGENT_SKILL_REGISTRY.md): planning-with-files (multi-stage work,
  checkpoints; modified local instruction-only variant: no hooks,
  allowed-tools, or scripts), systematic-debugging
  (failed validation, repeated failures), verification-before-completion
  (before any completion/PASS claim, audit COMPLETE, PR, handoff),
  receiving-code-review (review findings and revisions).
- Project checkpoint lives in docs/HANDOFF_STATE.md (committed, updated via
  integration); per-task checkpoint lives in the draft/task PR description or,
  before a PR exists, in pushed `Checkpoint MA:` commits (MA-C2). Never
  store secrets there. Do not create root task_plan.md/findings.md/progress.md.
- Owner approval gates are unchanged: no merge without the exact sentence,
  no implementation, no W2–W16 production without authorization.
