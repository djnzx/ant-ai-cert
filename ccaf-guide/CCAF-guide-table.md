# CCAF-guide: concepts to check mapped to the study material

Source: [CCAF-guide.md](CCAF-guide.md) (Section 6, task statements 1.1-5.6; Section 5 scenarios; Section 17 appendix). Study material: `study/<domain>/<task>/`, each topic has `1-concept-check.md` (Socratic tutor prompt) and `2-build-coach.md` (build exercise).

**Reading the table.** *KC* is the numbered item under "Key Concepts" in the topic's concept-check prompt; a letter in brackets is a sub-point inside that concept. Coverage, from the guide's Knowledge/Skills items against the study prompts:

| Coverage | Meaning |
|---|---|
| **Full** | A dedicated key concept states the point, normally with exam traps or a build step |
| **Strong** | Covered, but inside a broader concept or only in one clause |
| **Partial** | Related material exists; the guide's specific point is not stated |
| **Gap** | Not found in the study material |

Concepts were merged where a Knowledge and a Skills item of the guide say the same thing.


## Domain 1: Agentic Architecture & Orchestration (27%)

### 1.1 Agentic loops

Study: [concept check](../../study/1/1/1-concept-check.md) · [build: Build a Multi-Tool Agent Loop](../../study/1/1/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Loop lifecycle: request, inspect `stop_reason`, execute tools, return results | 1.1 | KC1 | Full | Four-step cycle; build steps 2-4 |
| `stop_reason` as the control signal (`tool_use` continues, `end_turn` stops) | 1.1 | KC2 | Full | Trap: `tool_choice` any creates infinite loops |
| Tool results appended to conversation history | 1.1 | KC3 | Full | Build step 3 (assistant turn + `tool_result`) |
| Model-driven decisions vs pre-configured decision trees | 1.1 | KC4 | Full |  |
| Anti-patterns: NL parsing, iteration cap as primary stop, text-content check | 1.1 | KC5 | Full | All three plus exam traps; build step 6 (cap as safety net only) |

### 1.2 Orchestration patterns

Study: [concept check](../../study/1/2/1-concept-check.md) · [build: Build a Hub-and-Spoke Research Coordinator](../../study/1/2/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Hub-and-spoke; all communication routed through the coordinator | 1.2 | KC1, KC3(d) | Full | Observability and error handling named |
| Subagent isolation (no inherited history, no shared memory) | 1.2 | KC2 | Full |  |
| Coordinator role: decomposition, delegation, aggregation, dynamic subagent selection | 1.2 | KC3(a) | Full |  |
| Scope partitioning to minimise duplication | 1.2 | KC3(b) | Full |  |
| Iterative refinement loop (evaluate gaps, re-delegate, re-synthesise) | 1.2 | KC3(c) | Strong | One clause inside KC3, not a standalone concept |
| Risk of overly narrow decomposition | 1.2 | KC4 | Full | Creative-industries example |

### 1.3 Subagent invocation and context passing

Study: [concept check](../../study/1/3/1-concept-check.md) · [build: Implement Context Passing with Structured Metadata](../../study/1/3/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| `Task` tool and `allowedTools` must include `"Task"` | 1.3 | KC1 | Full |  |
| `AgentDefinition` (description, system prompt, tool restrictions) | 1.3 | KC1 | Strong | Covered in KC1 and build step 2; no separate concept |
| Explicit context passing; no automatic inheritance | 1.3 | KC2 Rule 1 | Full |  |
| Structured content/metadata separation for attribution | 1.3 | KC2 Rule 2, KC3 | Full | Attribution failure pattern |
| Goal-oriented coordinator prompts | 1.3 | KC2 Rule 3 | Full |  |
| Parallel spawning (multiple `Task` calls in one response) | 1.3 | KC4 | Full |  |
| Fork-based session management | 1.3 | KC5 | Strong | Fork vs `--resume`; depth is in 1.7 |

### 1.4 Workflow enforcement and handoff

Study: [concept check](../../study/1/4/1-concept-check.md) · [build: Build a Prerequisite Gate for Financial Operations](../../study/1/4/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Programmatic enforcement vs prompt guidance | 1.4 | KC1 | Full | Probabilistic vs deterministic |
| When deterministic compliance is required (financial, security, compliance) | 1.4 | KC2 | Full | Decision rule; trap: prompts/few-shot for high stakes |
| Prerequisite gates (block `process_refund` until `get_customer`) | 1.4 | KC3 | Full | Build exercise |
| Multi-concern request decomposition, parallel investigation | 1.4 | KC4 | Full | Trap: one item at a time |
| Structured handoff for human agents without transcript | 1.4 | KC5 | Full | Trap: incomplete summaries |

### 1.5 Agent SDK hooks

Study: [concept check](../../study/1/5/1-concept-check.md) · [build: Implement Agent SDK Hooks for Normalisation and Policy Enforcement](../../study/1/5/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| PostToolUse hooks intercept results before the model sees them | 1.5 | KC1, KC2 | Full |  |
| Normalising heterogeneous formats (timestamps, status codes) | 1.5 | KC2 | Full |  |
| Tool-call interception hooks (block refunds above threshold, redirect to escalation) | 1.5 | KC1, KC3 | Full | Described as PreToolUse |
| Hooks (deterministic) vs prompts (probabilistic) | 1.5 | KC4 | Full |  |

### 1.6 Task decomposition strategies

Study: [concept check](../../study/1/6/1-concept-check.md) · [build: Build a Multi-Pass Code Review Pipeline](../../study/1/6/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Fixed sequential pipelines (prompt chaining) | 1.6 | KC1 | Full |  |
| Dynamic adaptive decomposition | 1.6 | KC2 | Full |  |
| Choosing the pattern for the workflow | 1.6 | KC3 | Full |  |
| Attention dilution in single-pass review | 1.6 | KC4 | Full |  |
| Per-file passes plus cross-file integration pass | 1.6 | KC5 | Full | Build exercise |
| Open-ended tasks: map structure, prioritise, adapt plan (legacy-test example) | 1.6 | KC2, KC3 | Strong | Covered through dynamic decomposition; legacy example present |

### 1.7 Session state and resumption

Study: [concept check](../../study/1/7/1-concept-check.md) · [build: Implement Session Management Strategies](../../study/1/7/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Named session resumption with `--resume` | 1.7 | KC1 | Full |  |
| `fork_session` for divergent branches | 1.7 | KC1 | Full |  |
| Informing a resumed session about file changes (targeted re-analysis) | 1.7 | KC3 | Full |  |
| Stale tool results; fresh start with structured summary | 1.7 | KC1, KC2 | Full |  |
| Choosing resume vs fork vs fresh start | 1.7 | KC4 | Full | Decision matrix |


## Domain 2: Tool Design & MCP Integration (18%)

### 2.1 Tool interface design

Study: [concept check](../../study/2/1/1-concept-check.md) · [build: Design Tool Descriptions That Eliminate Misrouting](../../study/2/1/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Descriptions as the primary selection mechanism | 2.1 | KC1 | Full | Five components of a good description |
| Ambiguous or overlapping descriptions cause misrouting | 2.1 | KC2 | Full | `get_customer` vs `lookup_order` |
| Renaming tools to remove overlap | 2.1 | KC5 | Full | `analyze_content` to `extract_web_results` |
| Splitting generic tools into purpose-specific ones | 2.1 | KC4 | Full |  |
| System-prompt keyword sensitivity overriding descriptions | 2.1 | KC6 | Full |  |
| Choosing the remedy by tool count (descriptions vs distribution) | 2.1 | KC3 | Full | Extra: links to 2.3 |

### 2.2 Structured error responses

Study: [concept check](../../study/2/2/1-concept-check.md) · [build: Build Structured Error Responses for All Four Categories](../../study/2/2/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| MCP `isError` flag | 2.2 | KC1 | Full |  |
| Transient, validation, business and permission errors | 2.2 | KC2 | Full | Guide's own metadata list names only three categories; the study uses four |
| Uniform generic errors block recovery | 2.2 | KC2, KC3 | Strong | Anti-pattern list; no standalone concept |
| Structured metadata: `errorCategory`, `isRetryable`, description | 2.2 | KC3 | Full |  |
| Customer-friendly explanations for business-rule violations | 2.2 | KC3 | Partial | Human-readable description covered; customer-facing wording not stressed |
| Local recovery in subagents; propagate only unresolved errors with partial results | 2.2 | KC5 | Full | Deepened in 5.3 |
| Access failure vs valid empty result | 2.2 | KC4 | Full | Called the most critical distinction |

### 2.3 Tool distribution and tool choice

Study: [concept check](../../study/2/3/1-concept-check.md) · [build: Configure Tool Distribution Across a Multi-Agent System](../../study/2/3/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Too many tools (18 vs 4-5) degrades selection | 2.3 | KC1 | Full |  |
| Misuse of out-of-role tools (synthesis agent searching the web) | 2.3 | KC1, KC6 | Strong |  |
| Role-scoped tool sets | 2.3 | KC6 | Full |  |
| Constrained replacements (`fetch_url` to `load_document`) | 2.3 | KC5 | Full |  |
| Scoped cross-role tools (`verify_fact`) for high-frequency needs | 2.3 | KC4 | Full | Sample question 9 |
| `tool_choice`: auto, any, forced | 2.3 | KC3 | Full | Includes a dated note that current models reject any/forced |
| Forced tool first, then follow-up turns | 2.3 | KC3 | Strong |  |

### 2.4 MCP server integration

Study: [concept check](../../study/2/4/1-concept-check.md) · [build: Configure MCP Servers with Scoping and Environment Variables](../../study/2/4/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Project `.mcp.json` vs user `~/.claude.json` | 2.4 | KC1 | Full |  |
| Environment variable expansion for secrets | 2.4 | KC2 | Full |  |
| All configured servers' tools available simultaneously | 2.4 | KC1 | Strong | Mentioned; multi-server access is listed as in-scope |
| MCP resources as content catalogues | 2.4 | KC3 | Full |  |
| Enhancing MCP tool descriptions so built-ins are not preferred | 2.4 | KC5 | Full |  |
| Community server vs custom build | 2.4 | KC4 | Full |  |

### 2.5 Built-in tools

Study: [concept check](../../study/2/5/1-concept-check.md) · [build: Trace and Refactor a Deprecated Function Using Built-in Tools](../../study/2/5/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Grep (content) vs Glob (path patterns) | 2.5 | KC1 | Full |  |
| Edit for unique matches; Read + Write fallback | 2.5 | KC2 | Full |  |
| Incremental codebase understanding (Grep, then Read) | 2.5 | KC3 | Full |  |
| Tracing usage across wrapper modules | 2.5 | KC4 | Full |  |
| Combined Grep + Glob scenario (deprecation) | 2.5 | KC5 | Full | Build exercise |
| Bash tool selection | 2.5 | - | Partial | Listed in the guide's tool set; no dedicated concept |


## Domain 3: Claude Code Configuration & Workflows (20%)

### 3.1 CLAUDE.md hierarchy and modular organisation

Study: [concept check](../../study/3/1/1-concept-check.md) · [build: Build a Multi-Level CLAUDE.md Configuration](../../study/3/1/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| User / project / directory hierarchy | 3.1 | KC1 | Full |  |
| User-level not shared via version control; diagnosing missing instructions | 3.1 | KC1 | Full | New-team-member case |
| `@` import for modular standards | 3.1 | KC2 | Full | Notes there is no `@import` keyword |
| `.claude/rules/` topic files | 3.1 | KC3 | Full |  |
| `/memory` to verify loaded files | 3.1 | KC4 | Full |  |

### 3.2 Custom slash commands and skills

Study: [concept check](../../study/3/2/1-concept-check.md) · [build: Create Custom Commands and Skills](../../study/3/2/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Project vs user scope for commands and skills | 3.2 | KC1-KC3 | Full |  |
| `SKILL.md` frontmatter (`context: fork`, `allowed-tools`, `argument-hint`) | 3.2 | KC4 | Full |  |
| `context: fork` for verbose or exploratory output | 3.2 | KC5 | Full |  |
| `allowed-tools` restricting tool access | 3.2 | KC6 | Full | Adds a dated note on actual behaviour |
| `argument-hint` prompting for parameters | 3.2 | KC7 | Full | Adds a dated note on actual behaviour |
| Skills (on demand) vs `CLAUDE.md` (always loaded) | 3.2 | KC8 | Full |  |
| Personal skill variants under different names | 3.2 | KC9 | Full |  |

### 3.3 Path-specific rules

Study: [concept check](../../study/3/3/1-concept-check.md) · [build: Configure Path-Specific Rules with Glob Patterns](../../study/3/3/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| `.claude/rules/` with `paths` frontmatter and globs | 3.3 | KC1 | Full |  |
| Load only on matching files (token efficiency) | 3.3 | KC3 | Full |  |
| Globs beat directory-level `CLAUDE.md` for scattered files | 3.3 | KC2, KC4 | Full | `**/*.test.tsx` |
| Rules vs root `CLAUDE.md` and vs skills | 3.3 | KC5, KC6 | Full | Extra comparison beyond the guide |

### 3.4 Plan mode vs direct execution

Study: [concept check](../../study/3/4/1-concept-check.md) · [build: Practice Plan Mode vs Direct Execution Decision-Making](../../study/3/4/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Plan mode for large, architectural, multi-file work | 3.4 | KC1, KC6 | Full |  |
| Direct execution for well-scoped changes | 3.4 | KC2 | Full |  |
| Explore subagent isolating verbose discovery | 3.4 | KC3 | Full |  |
| Plan, then execute (hybrid) | 3.4 | KC4 | Full |  |
| Decision criterion is ambiguity, not difficulty | 3.4 | KC5 | Full | Extra framing |

### 3.5 Iterative refinement

Study: [concept check](../../study/3/5/1-concept-check.md) · [build: Practice Iterative Refinement Techniques](../../study/3/5/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Concrete input/output examples (2-3) | 3.5 | KC1, KC5 | Full |  |
| Test-driven iteration, sharing failures | 3.5 | KC2 | Full |  |
| Interview pattern | 3.5 | KC3 | Full | Guide's cache-invalidation example not in the material |
| Interacting issues in one message vs independent issues sequentially | 3.5 | KC4 | Full |  |
| Test cases for edge cases (null values in migration scripts) | 3.5 | KC2 | Strong | Edge cases covered; the migration/null example is absent |

### 3.6 CI/CD integration

Study: [concept check](../../study/3/6/1-concept-check.md) · [build: Set Up a CI/CD Pipeline with Claude Code](../../study/3/6/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| `-p` / `--print` non-interactive mode | 3.6 | KC1 | Full | Sample question 10 |
| `--output-format json` with `--json-schema` | 3.6 | KC2 | Full |  |
| `CLAUDE.md` for CI context (standards, fixtures, review criteria) | 3.6 | KC5 | Full | Adds a dated note on `--bare` |
| Independent review instance vs self-review | 3.6 | KC3 | Full | Deepened in 4.6 |
| Prior findings in context; report only new issues | 3.6 | KC4 | Full |  |
| Existing tests in context to avoid duplicate test generation | 3.6 | KC5 | Strong |  |
| Batch vs real-time for CI workloads | 3.6 | KC6 | Full | Extra; deepened in 4.5 |


## Domain 4: Prompt Engineering & Structured Output (20%)

### 4.1 Explicit criteria in prompts

Study: [concept check](../../study/4/1/1-concept-check.md) · [build: Build an Explicit Criteria Code Review Prompt](../../study/4/1/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Explicit categorical criteria vs vague instructions | 4.1 | KC1 | Full |  |
| "Be conservative" / confidence filtering fails | 4.1 | KC1, KC5 | Full |  |
| False positives destroy trust across categories | 4.1 | KC2 | Full |  |
| Define what to report vs skip (bugs, security vs style) | 4.1 | KC1 | Strong |  |
| Temporarily disable noisy categories | 4.1 | KC3 | Full |  |
| Severity levels defined with code examples | 4.1 | KC4 | Full |  |

### 4.2 Few-shot prompting

Study: [concept check](../../study/4/2/1-concept-check.md) · [build: Build a Few-Shot Enhanced Extraction Prompt](../../study/4/2/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Few-shot as the most effective consistency technique | 4.2 | KC1 | Full |  |
| Ambiguous-case handling (tool selection, coverage gaps) | 4.2 | KC2 | Strong | Branch-level coverage example not found |
| 2-4 targeted examples with reasoning | 4.2 | KC3 | Full | Includes a dated note |
| Generalisation to novel patterns | 4.2 | KC4 | Full |  |
| Fewer hallucinations on varied document structures | 4.2 | KC5 | Full |  |
| Examples fixing empty/null extraction | 4.2 | KC2 | Full |  |
| Examples showing the output format (location, issue, severity, fix) | 4.2 | KC2 | Partial | Format consistency covered; the four-field review format is not spelled out |
| Informal measurements in extraction | 4.2 | - | Gap | Not found in the material |
| Acceptable patterns vs genuine issues to cut false positives | 4.2 | KC2 | Partial | Judgement-call consistency covered; not framed around false positives |

### 4.3 Structured output with `tool_use`

Study: [concept check](../../study/4/3/1-concept-check.md) · [build: Build a Structured Extraction Tool with JSON Schema](../../study/4/3/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| `tool_use` + JSON schema removes syntax errors | 4.3 | KC1 | Full |  |
| `tool_choice` auto / any / forced | 4.3 | KC2 | Full | Includes a dated model-compatibility note |
| Schemas do not prevent semantic errors | 4.3 | KC3 | Full |  |
| Required vs optional; nullable fields prevent fabrication | 4.3 | KC4 | Full |  |
| Enums with "unclear" and "other" + detail | 4.3 | KC5 | Full |  |
| Format normalisation rules alongside strict schemas | 4.3 | KC1-KC5 | Strong | Term appears in the material; not a standalone concept |

### 4.4 Validation, retry and feedback loops

Study: [concept check](../../study/4/4/1-concept-check.md) · [build: Build a Validation-Retry Loop for Document Extraction](../../study/4/4/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Retry with document + failed output + specific error | 4.4 | KC1 | Full |  |
| Retry limits (absent information) | 4.4 | KC2 | Full |  |
| Semantic vs schema-syntax errors | 4.4 | KC5 | Full | Adds `strict: true` |
| Self-correction fields (`calculated_total`, `conflict_detected`) | 4.4 | KC3 | Full |  |
| `detected_pattern` for dismissal analysis | 4.4 | KC4 | Full |  |
| Pydantic validation in the loop | 4.4 | KC1-KC5 | Strong | Named in the material |

### 4.5 Batch processing

Study: [concept check](../../study/4/5/1-concept-check.md) · [build: Design a Batch Processing Strategy](../../study/4/5/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Batches API: 50% saving, 24 h window, no SLA | 4.5 | KC1 | Full |  |
| Match API to latency need (blocking vs overnight) | 4.5 | KC2 | Full | Called the most tested concept |
| No multi-turn tool calling in a batch | 4.5 | KC6 | Full |  |
| `custom_id` correlation and failure resubmission | 4.5 | KC4 | Full |  |
| Submission frequency from SLA (4 h windows for a 30 h SLA) | 4.5 | KC3 | Full |  |
| Refine prompts on a sample before the full batch | 4.5 | KC5 | Full |  |

### 4.6 Multi-instance and multi-pass review

Study: [concept check](../../study/4/6/1-concept-check.md) · [build: Build a Multi-Pass Code Review System](../../study/4/6/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Self-review limitation (retained reasoning) | 4.6 | KC1 | Full |  |
| Independent instance beats self-review and extended thinking | 4.6 | KC1 | Full |  |
| Per-file passes + integration pass | 4.6 | KC2 | Full |  |
| Larger context does not fix attention dilution | 4.6 | KC3 | Full | Sample question 12 |
| Confidence-reporting verification pass for routing | 4.6 | KC4, KC5 | Full |  |


## Domain 5: Context Management & Reliability (15%)

### 5.1 Context window management

Study: [concept check](../../study/5/1/1-concept-check.md) · [build: Build a Persistent Case Facts Context Manager](../../study/5/1/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Progressive summarisation loses numbers, dates, expectations | 5.1 | KC1 | Full |  |
| Lost in the middle; summaries first, section headers | 5.1 | KC2 | Full |  |
| Tool results consume tokens; trim to relevant fields | 5.1 | KC3 | Full |  |
| Complete history in each API request | 5.1 | KC4 | Full |  |
| Persistent case-facts block outside summarised history | 5.1 | KC5 | Full | Multi-issue layer included |
| Subagent metadata (dates, locations, method) in outputs | 5.1 | KC6 | Full |  |
| Upstream agents return structured data, not reasoning chains | 5.1 | KC6 | Full |  |

### 5.2 Escalation and ambiguity

Study: [concept check](../../study/5/2/1-concept-check.md) · [build: Build an Escalation Decision Engine](../../study/5/2/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Valid triggers: human request, policy gap, no progress | 5.2 | KC1 | Full |  |
| Immediate escalation on explicit request | 5.2 | KC1, KC3 | Full |  |
| Sentiment and self-reported confidence are unreliable | 5.2 | KC2 | Full |  |
| Acknowledge frustration, escalate only if reiterated | 5.2 | KC3 | Full |  |
| Multiple customer matches: ask for identifiers | 5.2 | KC4 | Full |  |
| Explicit criteria with few-shot examples in the prompt | 5.2 | KC5 | Full |  |

### 5.3 Error propagation in multi-agent systems

Study: [concept check](../../study/5/3/1-concept-check.md) · [build: Build a Structured Error Propagation System](../../study/5/3/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Structured error context (type, query, partial results, alternatives) | 5.3 | KC1 | Full |  |
| Generic status hides context; silent suppression anti-pattern | 5.3 | KC2 | Full |  |
| Whole-workflow termination anti-pattern | 5.3 | KC3 | Full |  |
| Access failure vs valid empty result | 5.3 | KC4 | Full |  |
| Local recovery before propagating | 5.3 | KC6 | Full |  |
| Coverage annotations in synthesis output | 5.3 | KC5 | Full |  |

### 5.4 Codebase exploration and context degradation

Study: [concept check](../../study/5/4/1-concept-check.md) · [build: Build a Context-Resilient Codebase Explorer](../../study/5/4/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Context degradation ("typical patterns") | 5.4 | KC1 | Full |  |
| Scratchpad files | 5.4 | KC2 | Full |  |
| Subagent delegation for specific questions | 5.4 | KC3 | Full |  |
| Summary injection between phases | 5.4 | KC4 | Full |  |
| Crash recovery via manifests | 5.4 | KC6 | Full |  |
| `/compact` | 5.4 | KC5 | Full |  |

### 5.5 Human review and confidence calibration

Study: [concept check](../../study/5/5/1-concept-check.md) · [build: Build a Confidence-Calibrated Review Router](../../study/5/5/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Aggregate accuracy hides segment failures | 5.5 | KC1, KC5 | Full |  |
| Stratified sampling of high-confidence extractions | 5.5 | KC2 | Full | Novel-pattern detection covered |
| Field-level confidence calibrated on labelled sets | 5.5 | KC3, KC4 | Full |  |
| Accuracy by document type and field before automating | 5.5 | KC5 | Full |  |
| Route low confidence / ambiguous sources; prioritise reviewer capacity | 5.5 | KC6 | Full |  |

### 5.6 Information provenance and multi-source synthesis

Study: [concept check](../../study/5/6/1-concept-check.md) · [build: Build a Provenance-Preserving Synthesis Pipeline](../../study/5/6/2-build-coach.md)

| Concept to check | Study topic | Concept ref | Coverage | Note |
|---|---|---|---|---|
| Attribution lost in summarisation | 5.6 | KC5 | Full |  |
| Structured claim-source mappings | 5.6 | KC1 | Full | Five elements |
| Conflicts annotated with both values and sources | 5.6 | KC2 | Full |  |
| Publication/collection dates; temporal differences | 5.6 | KC3, KC6 | Full |  |
| Content-appropriate rendering (tables, prose, lists) | 5.6 | KC4 | Full |  |
| Report sections separating established from contested findings | 5.6 | - | Partial | Conflict annotation covered; the established/contested layout is not |
| Document analysis passes conflicts to the coordinator before synthesis | 5.6 | KC2 | Partial | Dual attribution covered; coordinator hand-off not stated |


## Exam scenarios (guide Section 5)

The study folder is organised by task statement, not by scenario, so each scenario maps to the topics its primary domains draw on.

| Scenario | Study topics that serve it | Coverage | Note |
|---|---|---|---|
| 1. Customer Support Resolution Agent | 1.1, 1.4, 1.5, 2.1, 2.2, 5.1, 5.2 | Strong | Sample questions 1-3 are built on this scenario; its concepts are spread over seven topics |
| 2. Code Generation with Claude Code | 3.1, 3.2, 3.3, 3.4, 5.4 | Full |  |
| 3. Multi-Agent Research System | 1.2, 1.3, 2.3, 5.3, 5.6 | Full | Sample questions 7-9 |
| 4. Developer Productivity with Claude | 2.4, 2.5, 3.1, 3.2, 5.4 | Full |  |
| 5. Claude Code for CI | 3.6, 4.1, 4.5, 4.6 | Full | Sample questions 10-12 |
| 6. Structured Data Extraction | 4.2, 4.3, 4.4, 4.5, 5.5 | Full |  |


## Appendix technologies (guide Section 17)

| Technology or concept | Study topic | Coverage | Note |
|---|---|---|---|
| Claude Agent SDK: loops, hooks, `Task`, `allowedTools` | 1.1, 1.3, 1.5 | Full |  |
| MCP: servers, tools, resources, `isError`, `.mcp.json`, env expansion | 2.2, 2.4 | Full |  |
| Claude Code: hierarchy, rules, commands, skills, plan mode, `/memory`, `/compact`, `--resume`, `fork_session`, Explore | 3.1-3.4, 1.7, 5.4 | Full |  |
| Claude Code CLI: `-p`, `--output-format json`, `--json-schema` | 3.6 | Full |  |
| Claude API: `tool_use`, `tool_choice`, `stop_reason`, `max_tokens`, system prompts | 1.1, 2.3, 4.3 | Strong | `max_tokens` is not a concept in any topic |
| Message Batches API | 4.5 | Full |  |
| JSON Schema: required/optional, enum, nullable, "other" + detail, strict mode | 4.3, 4.4 | Full |  |
| Pydantic validation | 4.4 | Strong | Named inside the retry loop |
| Built-in tools: Read, Write, Edit, Bash, Grep, Glob | 2.5 | Strong | Bash is thin |
| Few-shot prompting | 4.2 | Full |  |
| Prompt chaining | 1.6 | Full |  |
| Context window management: budgets, summarisation, lost in the middle, scratchpads | 5.1, 5.4 | Full |  |
| Session management | 1.7 | Full |  |
| Confidence scoring, calibration, stratified sampling | 5.5, 4.6 | Full |  |


## Summary

| Coverage | Concepts | Share |
|---|---|---|
| Full | 157 | 88 % |
| Strong | 14 | 8 % |
| Partial | 6 | 3 % |
| Gap | 1 | 1 % |
| **Total** | **178** | |

Open points, in the order they were found:

- **4.2 Gap:** informal measurements in extraction.
- **4.2 Partial:** the four-field review format (location, issue, severity, suggested fix) and acceptable-vs-genuine pattern examples.
- **5.6 Partial:** report layout separating established from contested findings; hand-off of conflicts to the coordinator.
- **2.2 Partial:** customer-friendly wording for business-rule errors.
- **2.5 Partial:** Bash has no dedicated concept.
- **3.5 Strong, not Full:** the null-values-in-migration-scripts and cache-invalidation examples are absent.
- Section 8 exercises (four) are covered by the build-coach exercises of the matching topics but are not mapped row by row.
