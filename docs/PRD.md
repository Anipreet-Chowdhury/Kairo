# Kairo — Product Requirements Document

> Intelligent academic workload planning for students, teams, and educators.

| Field | Value |
| --- | --- |
| Document version | 0.1 |
| Product | Kairo |
| Date | December 1, 2026 |
| Status | Initial product discovery complete; implementation specification draft |
| First MVP | v0.3 — Individual intelligent planning |
| Product owner | Kairo maintainer |
| Source | README.md, conceptual architecture and data-flow diagrams, and approved product decisions PD-001–PD-015 |

This document consolidates the approved product direction and requirements. It defines what Kairo must accomplish, not a finalized implementation architecture. Proposed technical choices, release assignments, quantitative targets and acceptance criteria are identified as such where they have not been separately approved. Changes to approved scope should be recorded and reviewed rather than silently introduced during implementation.

## 1. Product overview

Kairo is an AI-powered academic task management and workload optimization platform. It transforms course documents and student-provided information into verified academic requirements, actionable tasks and feasible, personalized execution plans.

Kairo is the successor to ProjectPath, a University of Toronto engineering capstone project that explored syllabus parsing, task extraction, transformer-based classification, decomposition and resource allocation. Kairo extends that work into a production-oriented platform with reliable application services, data pipelines, applied AI, optimization, analytics and cloud deployment.

### 1.1 Problem statement

Students must coordinate assessments, deadlines, lectures, tutorials, personal commitments and limited study time across multiple courses. Course requirements are often distributed across documents and change during the semester. Traditional task management tools generally leave the work of interpreting academic requirements, estimating effort, prioritizing and scheduling to the student.

Collaborative projects introduce additional constraints: task dependencies, differences in competency, individual availability, equitable workloads and shared deadlines. Educators lack consolidated visibility into workload patterns and potential course-level bottlenecks.

### 1.2 Product vision

Kairo should help answer:

- What academic work is required?
- How should that work be decomposed and prioritized?
- When can it be completed within the student's available capacity?
- In collaborative settings, who should perform each task?
- How should plans adapt when academic requirements or student circumstances change?
- What workload and execution insights can appropriately be shared with educators?

### 1.3 Product principles

1. **Student agency:** AI assists decisions; the student retains authority over personal academic plans.
2. **Individual-first, collaboration-ready:** validate the individual workflow before implementing teams and professor supervision. Avoid fundamental domain redesign when expanding.
3. **Academic integrity of information:** preserve source evidence, distinguish verified facts from estimates, and make uncertainty visible.
4. **Feasibility before optimization:** deterministic validation enforces hard constraints; generated recommendations cannot silently override them.
5. **Progressive personalization:** deliver useful results with limited input; improve using appropriate evidence as it becomes available.
6. **Privacy by default:** personal schedules, grades, energy ratings and unrelated coursework are not automatically visible to educators or teammates.
7. **Incremental engineering:** introduce technologies only when justified; ship working, tested increments.

## 2. Users and access model

| Persona | Primary needs | Release focus |
| --- | --- | --- |
| Student | Manage courses and assessments, verify extracted information, generate tasks, plan study time, track progress and revise plans | v0.1–v0.3 |
| Team lead / team member | Coordinate shared projects, assign tasks, manage dependencies and workloads, agree on schedules | v0.4 onward |
| Professor | Maintain official course requirements, supervise authorized academic activities and inspect appropriate course-level workload and progress analytics | v0.5 onward |

Team leadership is a proposed resource-scoped permission rather than a mutually exclusive account type. A student may lead one team and be a member of another. Ownership, responsibility, membership and supervision must remain distinguishable. Professor access is restricted to authorized course resources and appropriately shared or aggregated information; exact access rules will be specified before educator functionality ships.

### 2.1 Hybrid course ownership (PD-003)

Students must be able to use Kairo without professor or institutional participation. Initially, they create and maintain personal courses. Later, professors can publish official course offerings with centrally maintained academic requirements and enrollments. Official academic requirements are distinct from personal target dates, task breakdowns, schedules and preferences. Linking or migrating personal courses to official offerings is a proposed future capability; its reconciliation rules are not finalized.

## 3. Scope and release strategy

The first genuine MVP is **v0.3**, delivering the end-to-end individual syllabus-to-schedule workflow. A basic task manager is a foundation milestone, not the product's MVP.

| Release | Milestone | Intended scope |
| --- | --- | --- |
| v0.0 | Engineering foundations | Repository, reproducible development environment, API and database connectivity, automated checks, initial documentation |
| v0.1 | Academic management | Accounts, academic profile, semesters, personal courses, manually entered assessments, tasks and basic dashboard |
| v0.2 | Document intelligence | PDF ingestion, asynchronous extraction, provenance, uncertainty, verification and document reconciliation |
| **v0.3** | **Individual intelligent planning (MVP)** | Assessment and task classification, decomposition, required-skill identification, effort estimation, availability, dependency-aware scheduling, multi-horizon planning, progress and feedback |
| v0.4 | Collaborative intelligence | Teams, shared projects, basic workload allocation, collaborative task and schedule management |
| v0.5 | Educator intelligence | Official course offerings, authorized supervision, centralized academic updates and course analytics |
| v0.6 | Contextual intelligence | Proposed sequencing for syllabus Q&A, semantic retrieval and advanced integrations |
| v1.0 | Integrated production platform | Extensible hierarchical skill taxonomy, diagnostic tests, evidence-based competency modelling, performance- and learning-oriented allocation, integration and refinement |

The individual-first sequence, v0.3 MVP boundary and deferral of advanced skill/dual-allocation capabilities to v1.0 are approved. Intermediate release assignments are a working roadmap, not fixed delivery commitments. Releases should be independently deployable and tested; security, reliability and documentation are ongoing requirements, not work deferred to v1.0.

### 3.1 MVP boundary

The MVP includes personal academic management, manual entry and PDF syllabus extraction; review and correction of extracted information; classification and adaptive task decomposition with a standardized fallback; task dependencies and effort estimates; personal availability, verified lecture/tutorial commitments and feasible schedules; incremental and provisional planning; human approval, versioning, progress tracking and feedback. Optional self-reported competency can provide lightweight personalization without formal testing.

The MVP does not require institutional adoption, collaborative resource allocation, professor dashboards, a governed hierarchical skill taxonomy, diagnostic tests, custom model training, RAG-based syllabus Q&A, BigQuery analytics or advanced autonomous execution. Google Calendar integration is a candidate, not a launch dependency; manual availability is sufficient for validating scheduling. Google Drive, Gmail and Slack integrations are longer-term candidates.

Feedback collection is in scope as a product requirement; the precise release sequencing of individual feedback signals and advanced statistical personalization remains to be determined.

## 4. Primary user journey (UJ-001)

The following draft journey implements progressive onboarding (PD-009) and human-in-the-loop planning (PD-001).

1. Create an account and establish the user's time zone.
2. Create an academic semester with start and end dates.
3. Add a personal course and optionally upload a syllabus or enter information manually.
4. Review and correct extracted academic information before confirming it.
5. Confirm lecture/tutorial sections and configure availability, existing commitments and working preferences.
6. Generate classified assessment tasks, dependencies and effort estimates using available academic context.
7. Review, edit, reject or approve the proposed task breakdown.
8. Generate a unified schedule across currently known coursework.
9. Review feasibility, risks, assumptions and proposed changes; approve or reject the schedule.
10. Execute work, track progress, provide optional feedback and revise the plan as circumstances change.

This is not a mandatory linear wizard. Users may add courses incrementally, resume onboarding, change availability or enter new assessments at any time. Collect additional profile details only when relevant. University, program, year of study, skill information, grades and productivity preferences are optional; availability is required before generating a schedule. Authentication method and the exact minimum profile fields remain design decisions.

## 5. Functional requirements

Requirements with previously drafted identifiers retain those identifiers. Additional identifiers organize approved capabilities into a traceable specification; they do not imply that every implementation detail has been approved.

### 5.1 Onboarding (PD-009)

| ID | Requirement |
| --- | --- |
| FR-ONB-001 | Create and authenticate user accounts. |
| FR-ONB-002 | Establish and modify academic profiles. |
| FR-ONB-003 | Skip optional profile information. |
| FR-ONB-004 | Resume incomplete onboarding without repeating saved steps. |
| FR-ONB-005 | Enter academic information manually without uploading documents. |
| FR-ONB-006 | Request additional information when it is required by a feature. |
| FR-ONB-007 | Modify onboarding information after completion. |

### 5.2 Academic management (PD-002, PD-003)

| ID | Requirement |
| --- | --- |
| FR-ACD-001 | Create and manage academic semesters and personal courses. |
| FR-ACD-002 | Create, edit and manage assessments and associated tasks manually. |
| FR-ACD-003 | Display coursework, deadlines, tasks and progress in a student dashboard. |
| FR-ACD-004 | Support future official course offerings, enrollment and shared assessment definitions without making professor participation mandatory. |
| FR-ACD-005 | Distinguish official academic requirements from personal targets and execution plans. |

The conceptual domain hierarchy is semester → course → assessment → tasks → work sessions. A task represents a unit of work; a work session represents a calendar allocation toward that work. This is a proposed domain model, not a physical relational schema.

### 5.3 Document intelligence (PD-004)

Kairo ingests syllabi and related course documents, extracts structured academic information and retains supporting evidence. PDF is the initial target format. Support for scanned PDFs/OCR, additional file types and external document imports will be evaluated separately.

The following 15 extraction requirements are approved. Extract fields when present; absent information must remain unknown rather than fabricated. Not every field belongs directly to an assessment record.

| ID | Information | Purpose |
| --- | --- | --- |
| EX-01 | Assessment name | Identification |
| EX-02 | Assessment type | Classification |
| EX-03 | Description and requirements | Understand deliverables |
| EX-04 | Due date and time | Scheduling constraints |
| EX-05 | Grade weighting | Prioritization |
| EX-06 | Individual or group assessment | Future allocation strategy |
| EX-07 | Source page and supporting text | Verification and lineage |
| EX-08 | Extraction confidence / uncertainty | Identify review needs |
| EX-09 | Release date | Earliest permissible start |
| EX-10 | Late submission policy | Deadline risk assessment |
| EX-11 | Submission instructions | Completion requirements |
| EX-12 | Recurring assessment patterns | Recurring workload generation |
| EX-13 | Grading rubric | Criterion coverage and prioritization |
| EX-14 | Course learning objectives | Academic alignment of generated tasks |
| EX-15 | Lecture and tutorial schedules | Student-approved calendar commitments |

Provenance should accompany extracted facts at an appropriate field level. Model self-reported confidence is not automatically a calibrated probability. When multiple sections or recurring timetable patterns are identified, the student confirms applicable commitments before they are treated as busy time. Rubric importance influences priorities but does not directly determine effort. Learning objectives guide task generation without changing official deliverables.

### 5.4 Document reconciliation (PD-012)

| ID | Requirement |
| --- | --- |
| FR-REC-001 | Identify potentially duplicate assessments across documents. |
| FR-REC-002 | Detect conflicting academic information. |
| FR-REC-003 | Evaluate source provenance and authority. |
| FR-REC-004 | Recommend field-level changes. |
| FR-REC-005 | Allow students to accept or reject individual changes. |
| FR-REC-006 | Preserve historical academic information and supporting evidence. |
| FR-REC-007 | Identify downstream impacts on tasks and schedules. |
| FR-REC-008 | Propose revised execution plans. |
| FR-REC-009 | Prevent duplicate records during repeated document processing. |

Consequential changes require student confirmation in the MVP. A newer document is not automatically authoritative. Matching rules, authority hierarchy and versioning implementation remain open. Future official course updates must respect the distinct authority of professors over official requirements and students over personal execution plans.

### 5.5 Intelligent task decomposition (PD-005, PD-013)

Kairo classifies assessments, uses academic context to generate actionable tasks, identifies required skills, estimates effort and validates dependencies. Students can review, modify, reject or approve generated breakdowns. Decomposition adapts to assessment complexity, competency, classification, rubric, historical performance and preferences when evidence is sufficient; a standardized fallback is mandatory when it is not.

The following 14 task attributes are approved:

| ID | Attribute |
| --- | --- |
| TA-01 | Task name |
| TA-02 | Task description |
| TA-03 | Parent assessment |
| TA-04 | Task category |
| TA-05 | Estimated effort |
| TA-06 | Task dependencies |
| TA-07 | Required skills |
| TA-08 | Completion criteria |
| TA-09 | Relevant rubric criteria |
| TA-10 | Priority |
| TA-11 | Task status |
| TA-12 | Estimation uncertainty |
| TA-13 | Relevant learning objectives |
| TA-14 | Whether work can be split across sessions |

Assessment classification and task classification are distinct. An assignment may contain research, design, implementation, validation and documentation tasks. A classification capability maps tasks into common categories and types, enabling reuse of decomposition patterns and category-specific estimation improvements. A proposed initial taxonomy is learning, research, problem solving, implementation, design, validation, documentation, communication and administration. The final taxonomy and model approach are not selected.

Hierarchical decomposition should be controlled. Proposed engineering rule: schedule only executable leaf tasks and aggregate parent effort/progress to avoid double-counting. Validate dependency graphs and reject cycles. The depth limit, granularity thresholds and representation of task groups are open technical decisions. System-assigned identifiers, status and integrity constraints are not trusted to model output alone.

### 5.6 Scheduling and optimization (PD-006)

The scheduling engine uses approved tasks, availability, deadlines, dependencies, workload limits and preferences. It generates feasible recommendations rather than unconditionally activating them.

#### Hard constraints

| ID | Constraint |
| --- | --- |
| HC-01 | Respect calendar availability and prevent overlapping commitments. |
| HC-02 | Respect release dates and restrictions on when work may begin. |
| HC-03 | Complete scheduled assessment work before confirmed deadlines when feasible. |
| HC-04 | Respect task dependencies and prerequisite completion. |
| HC-05 | Allocate uninterrupted sessions for non-splittable tasks. |
| HC-06 | Preserve locked calendar events unless the user explicitly authorizes changes. |
| HC-07 | Respect student-defined maximum working hours. |

If no schedule can satisfy the applicable hard constraints, report infeasibility and explain unmet requirements or capacity shortfalls. Do not silently discard tasks, move locked commitments or violate deadlines. A partial recommendation, if offered, must explicitly identify unscheduled work and must not be presented as a complete feasible plan.

#### Optimization objectives

| ID | Objective |
| --- | --- |
| SO-01 | Minimize deadline risk. |
| SO-02 | Prioritize high-value assessments. |
| SO-03 | Balance daily workload. |
| SO-04 | Minimize context switching. |
| SO-05 | Respect preferred working hours. |
| SO-06 | Minimize schedule fragmentation. |
| SO-07 | Account for estimation uncertainty. |
| SO-08 | Preserve existing plans where possible. |
| SO-09 | Distribute learning over time. |

Energy and productivity feedback are approved under PD-007. A separate SO-10 objective aligning task demands with observed productivity patterns is proposed, not yet approved as an additional optimization objective. The solver, normalized objective functions, weights and conflict-resolution policy are open. AI may suggest estimates and priorities; application logic validates constraints.

### 5.7 Incremental global planning (PD-010)

| ID | Requirement |
| --- | --- |
| FR-PLN-001 | Generate plans from currently available academic information. |
| FR-PLN-002 | Identify courses with incomplete academic information. |
| FR-PLN-003 | Optimize across multiple courses simultaneously. |
| FR-PLN-004 | Detect changes that invalidate existing plans. |
| FR-PLN-005 | Propose revisions as new information becomes available. |
| FR-PLN-006 | Preserve completed work and locked commitments during replanning. |
| FR-PLN-007 | Present differences between existing and proposed schedules. |
| FR-PLN-008 | Maintain historical versions of approved schedules. |
| FR-PLN-009 | Allow students to accept or reject proposed revisions. |

Keep generated proposals, approved plans and actual execution history distinct. The current approved schedule remains active until a replacement is accepted, with explicit warnings if new facts make it infeasible or outdated.

### 5.8 Provisional academic planning (PD-011)

| ID | Requirement |
| --- | --- |
| FR-PRV-001 | Support assessments with unknown deadlines. |
| FR-PRV-002 | Generate provisional deadline estimates using available context. |
| FR-PRV-003 | Keep confirmed and estimated dates separate. |
| FR-PRV-004 | Allow students to modify provisional dates. |
| FR-PRV-005 | Incorporate provisional assessments into schedule optimization. |
| FR-PRV-006 | Detect differences between estimates and subsequently confirmed deadlines. |
| FR-PRV-007 | Recalculate deadline risk and propose revisions. |

A provisional date is a planning assumption, not an official deadline. It must remain labelled as such. Tentative preparation should not require access to unreleased materials or violate known release restrictions. Where evidence is insufficient for a meaningful estimate, retain unknown status and surface uncertainty.

### 5.9 Multi-horizon planning (PD-015)

Kairo supports different planning resolutions within a unified student plan:

| Horizon | Purpose | Proposed initial resolution |
| --- | --- | --- |
| Strategic | Major milestones, semester deadlines and long-term workload risks | Entire semester |
| Tactical | Forecast effort, preparation requirements and future capacity | Rolling four weeks |
| Operational | Allocate actionable tasks into precise calendar work sessions | Rolling seven days |

The multi-horizon approach is approved for v0.3; four-week and seven-day windows are proposed defaults, not fixed requirements. Long-term workload forecasts should influence near-term planning so distant large assessments are not ignored. The exact forecasting and cross-horizon allocation algorithm remains open.

### 5.10 Progress tracking and feedback (PD-007)

Approved lifecycle states are Proposed, Not started, In progress, Completed, Blocked and Cancelled. Proposed tasks require approval before execution planning. Blocked tasks can resume, and completed tasks can be reopened. Scheduling, overdue and dependency readiness should be represented separately from execution status. Detailed transitions and permissions will be specified in implementation design.

All 16 feedback signals are approved:

| ID | Signal | Domain |
| --- | --- | --- |
| FB-01 | Corrections to extracted assessment information | Extraction |
| FB-02 | Accepted and rejected generated assessments | Extraction |
| FB-03 | Corrections to task classifications | Planning |
| FB-04 | Modifications to generated tasks | Planning |
| FB-05 | Manually added or removed tasks | Planning |
| FB-06 | Accepted and rejected schedules | Planning |
| FB-07 | Manual scheduling adjustments | Planning |
| FB-08 | Corrections to estimated task effort | Planning |
| FB-09 | Actual time spent on tasks | Execution |
| FB-10 | Task completion timestamps | Execution |
| FB-11 | Incomplete or missed work sessions | Execution |
| FB-12 | Reasons for blocked tasks | Execution |
| FB-13 | Self-reported task difficulty | Execution |
| FB-14 | Student satisfaction with generated plans | Execution |
| FB-15 | Assessment grades and outcomes | Execution |
| FB-16 | Student energy and productivity ratings | Execution |

Preserve original estimates and subsequent adjustments for evaluation. Grade and energy signals should inform personalization where appropriate; neither alone measures competency or establishes causal relationships. Collection of optional personal feedback requires explicit consent. Grades and productivity ratings should be correctable, private by default and not automatically shared with professors. Personalization and shared model training are separate purposes; the latter requires separate consent.

Begin with explainable statistical adjustments and explicit preferences before considering predictive personalization. Detailed inference methods, evidence sufficiency, and the rollout of grade- and energy-aware adjustments remain open.

### 5.11 Future collaboration and educator capabilities (PD-002, PD-003, PD-014)

- Shared projects and team membership; resource-scoped team leadership and assignment permissions.
- Workload allocation considering individual availability, capacity, dependencies and fairness, extending the single-student scheduler.
- Official course offerings, centralized academic requirements and appropriate professor supervision.
- Authorized educator analytics for academic workload, task performance, student progress and bottlenecks; protect unrelated and private data.
- **v1.0:** an extensible hierarchical skill taxonomy, diagnostic skill tests and competency estimates with uncertainty.
- **v1.0:** both performance-oriented allocation (use demonstrated competency to support effective execution) and learning-oriented allocation (create appropriate opportunities for students to develop weaker skills while respecting feasibility and academic objectives).

The advanced skill assessment and dual allocation strategies are explicitly not MVP requirements. Detailed team and educator permissions, assessment validity, analytics aggregation rules and allocation policies require further design before implementation.

### 5.12 Contextual intelligence and integrations (future)

The long-term product vision includes syllabus Q&A, contextual recommendations, semantic retrieval and integrations with Google Calendar, Google Drive, Gmail and Slack. Provider selection, permissions, synchronization behavior and release scope are not finalized. No external integration is required to complete initial manual academic management.

## 6. Non-functional requirements (PD-008)

All 30 requirements below are approved. Implementation is phased with the relevant capabilities, but no public release should omit security, privacy or integrity controls applicable to the functionality it exposes.

| ID | Requirement |
| --- | --- |
| NFR-SEC-01 | Secure authentication and resource-scoped authorization. |
| NFR-SEC-02 | Encryption in transit and at rest. |
| NFR-SEC-03 | Secure secrets management. |
| NFR-SEC-04 | API rate limiting and abuse prevention. |
| NFR-SEC-05 | Audit logs for sensitive operations. |
| NFR-SEC-06 | Document upload validation and prompt injection defenses. |
| NFR-PRV-01 | Explicit consent for optional personal feedback collection. |
| NFR-PRV-02 | Student control over personal information and sharing. |
| NFR-PRV-03 | Account deletion and personal data export. |
| NFR-PRV-04 | Separate consent for shared model training. |
| NFR-PRV-05 | Restricted professor access to student information. |
| NFR-PRV-06 | Documented data retention policies. |
| NFR-REL-01 | Database constraints and transactional consistency. |
| NFR-REL-02 | Idempotent asynchronous processing. |
| NFR-REL-03 | Automated retries and failure recovery. |
| NFR-REL-04 | Database backups and tested restoration. |
| NFR-REL-05 | Versioned schedules and reversible automated changes. |
| NFR-AIQ-01 | Structured and validated model outputs. |
| NFR-AIQ-02 | Source provenance for extracted information. |
| NFR-AIQ-03 | Explicit representation of uncertainty. |
| NFR-AIQ-04 | Versioned prompts and models. |
| NFR-AIQ-05 | Repeatable model evaluation datasets. |
| NFR-AIQ-06 | AI inference cost and latency monitoring. |
| NFR-ENG-01 | Automated unit, integration and end-to-end testing. |
| NFR-ENG-02 | Continuous integration and deployment. |
| NFR-ENG-03 | Structured logging and application metrics. |
| NFR-ENG-04 | Error tracking and operational alerting. |
| NFR-ENG-05 | Reproducible local development environment. |
| NFR-ENG-06 | Documented APIs and architectural decisions. |
| NFR-ENG-07 | Accessibility and responsive web design. |

### 6.1 Provisional engineering quality targets

These are approved provisional targets, not measured capabilities, contractual SLAs or verified compliance claims. Establish representative datasets, request types, infrastructure, concurrency, measurement windows and test conditions before judging performance against them.

| Area | Initial target |
| --- | --- |
| API latency | p95 below 300 ms for ordinary database-backed requests |
| Frontend initial page load | Within 3 seconds under defined test conditions |
| Document processing | Within 60 seconds for a typical text-based syllabus |
| Task generation | Within 60 seconds per assessment |
| Schedule generation | Within 10 seconds for a typical individual workload |
| Monthly availability | 99.5% |
| Backup frequency | Daily automated database backups |
| Recovery point objective (RPO) | At most 24 hours of data loss |
| Recovery time objective (RTO) | Restore service within 4 hours |
| Accessibility | WCAG 2.2 AA target |
| Initial scalability | 1,000 registered users and 50 concurrently active users under a defined load test |
| Data integrity | Enforced database constraints and transactional consistency |

### 6.2 AI quality and product success measurement

Proposed evaluation measures, to be defined and benchmarked during implementation:

| Capability | Candidate measures |
| --- | --- |
| Extraction | Field-level correctness and completeness, unsupported values, provenance correctness, student correction rate |
| Classification | Accuracy, macro F1, per-category precision and recall, confusion matrix |
| Decomposition | Requirement/rubric coverage, invalid dependencies, acceptance/edit rate, usefulness ratings |
| Effort estimation | Estimated-versus-actual effort error and bias by task category, coverage of uncertainty estimates |
| Scheduling | Hard-constraint violations, feasible-plan rate on feasible inputs, accurate infeasibility reporting, deadline risk, schedule churn and generation latency |
| Execution | Task/session completion, planning adherence, student-reported satisfaction |
| Academic outcomes | Grade and workload trends where voluntarily provided, interpreted with confounding factors and uncertainty |
| AI operations | Inference cost, latency, failure rates and output-validation failures by model/prompt version |

No numerical model-accuracy or academic-outcome improvement threshold has yet been approved. Hard-constraint violations in schedules presented as feasible are unacceptable. Grade improvement is an objective to investigate, not a promised product outcome.

## 7. Acceptance criteria and release gates

The following draft acceptance criteria translate the approved decisions into testable behavior. They are a starting point for the engineering backlog; expand them into unit, integration and end-to-end cases as each feature is implemented.

| ID | Given / When | Expected result | Target release |
| --- | --- | --- | --- |
| AC-01 | A new user has no university or professor account; they sign up and create a course manually | They can independently manage coursework without institutional participation | v0.1 |
| AC-02 | A student leaves onboarding after saving a semester; they return | Saved information remains available and optional profile fields can be skipped | v0.1 |
| AC-03 | A user requests another student's private course or task through the API | Access is denied unless an applicable explicit authorization exists | v0.1 onward |
| AC-04 | A representative text-based syllabus contains assessments, policies and timetable information; it is processed | Supported facts are extracted into structured proposals with evidence; missing values remain unknown | v0.2 |
| AC-05 | An extracted deadline is wrong; the student corrects it | The corrected value is used after confirmation, and source evidence and correction history remain distinguishable | v0.2 |
| AC-06 | A document is processed again or describes an existing assignment with a changed deadline | Reprocessing does not duplicate records; material conflicts are identified and proposed updates require confirmation | v0.2 |
| AC-07 | A syllabus contains multiple lecture/tutorial sections | Only confirmed sections become busy calendar commitments | v0.3 |
| AC-08 | An assessment has a rubric and learning objectives; the student generates tasks | Proposed work addresses relevant criteria/objectives, preserves academic requirements, includes effort and dependencies, and supports review | v0.3 |
| AC-09 | No reliable skill profile exists; the student requests decomposition | A useful standardized breakdown is generated without requiring a diagnostic skill test | v0.3 |
| AC-10 | A generated task dependency graph contains a cycle | Invalid dependencies are rejected or surfaced for correction before scheduling | v0.3 |
| AC-11 | Approved tasks can fit within the student's availability and deadlines | The resulting feasible schedule satisfies every applicable hard constraint, including non-splittable sessions and maximum workload | v0.3 |
| AC-12 | Workload exceeds available capacity, or a non-splittable task cannot fit | Kairo reports infeasibility and explains the conflict; it does not silently violate constraints or omit work | v0.3 |
| AC-13 | Three of five known courses have confirmed information | A unified plan can be generated with visible incomplete-course indicators | v0.3 |
| AC-14 | An assessment deadline is TBD; a provisional date is estimated | The official deadline remains unknown; tentative planning is labelled and can be revised on confirmation | v0.3 |
| AC-15 | A new deadline invalidates an approved plan | A revision with differences and risk information is proposed; completed work, locked commitments and plan history are preserved | v0.3 |
| AC-16 | A student rejects a proposed schedule revision | The existing approved schedule remains active; outstanding risks remain visible | v0.3 |
| AC-17 | A student has an assessment due later in the semester requiring significant effort | The longer-term forecast exposes the upcoming workload and informs near-term planning | v0.3 |
| AC-18 | A student records actual effort after completing a task | Original and adjusted estimates, actual effort and completion history remain distinguishable | v0.3 |
| AC-19 | A student declines optional grade or energy feedback and shared-training consent | Core planning remains usable; no declined optional data is required, collected for that purpose or used for shared training | When applicable |
| AC-20 | A retry occurs after an interrupted document-processing job | Recovery does not create duplicate assessments or inconsistent state | v0.2 onward |
| AC-21 | An official course changes an assessment in a future release | Authorized students receive the updated requirements and can review affected personal plan revisions | v0.5 |
| AC-22 | A professor requests a student's unrelated private schedule or unshared feedback | Access is denied; authorized course analytics remain appropriately scoped | v0.5 |
| AC-23 | A team selects performance- or learning-oriented allocation | The system generates explainable proposals that respect workload, availability, dependencies and selected academic objectives | v1.0 |

### 7.1 MVP exit criteria

Proposed release gate for v0.3:

- Demonstrate the full account-to-course-to-syllabus-to-verified-assessment-to-approved-task-to-approved-schedule workflow on a representative academic semester.
- Support manual entry, incomplete information, document changes, task edits, infeasible schedules and plan revisions.
- Demonstrate multi-course and multi-horizon planning without dependencies on team, educator or advanced skill-testing features.
- Demonstrate progress tracking, effort feedback and student-controlled revisions.
- Pass applicable functional, security, privacy, reliability and automated regression checks. Record limitations and benchmark results against provisional targets; explicitly review any deviations before release.
- Deploy a reproducible working application with documented setup, operation, known limitations and recovery procedures.

## 8. Architecture direction and engineering boundaries

The README and supplied system architecture/data-flow diagrams describe the long-term target system, not an approved deployment topology. The initial engineering direction is a modular application, with separately executed asynchronous processing when needed. Preserve domain boundaries without prematurely introducing microservices.

| Area | Established stack or proposed direction |
| --- | --- |
| Frontend | React; TypeScript identified in the README |
| API | Python, FastAPI |
| Transactional database | PostgreSQL; Supabase versus independently managed PostgreSQL remains open |
| ORM and migrations | SQLAlchemy, Alembic |
| Queue/cache | Redis when justified by processing or caching needs |
| Workflow execution | Celery / Temporal candidates; evaluate before choosing |
| AI/ML | Structured LLM/NLP outputs, measurable extraction/classification/decomposition and estimation |
| Scheduling | Deterministic constraint validation and optimization; algorithm/solver open |
| Document storage | Object storage proposed for original uploads |
| Vector retrieval | pgvector or alternative vector store, deferred until retrieval use cases |
| Analytics | BigQuery candidate with a defined operational-to-analytical data pipeline |
| Infrastructure | Docker, GCP target direction, GitHub Actions proposed CI/CD implementation |
| Integrations | Google Calendar, Drive, Gmail and Slack, introduced according to validated scope |

Recommended initial architecture: a FastAPI modular monolith, React frontend and PostgreSQL database; add workers, object storage, Redis, AI services and analytical stores only when their use cases require them. This is a recommendation, not an approved architecture decision record (ADR).

### 8.1 Open engineering decisions

| Topic | Decision required before relevant implementation |
| --- | --- |
| Application architecture | Confirm module boundaries and deployment topology |
| Identity and access | Authentication provider/strategy, resource authorization and future course/team relationships |
| Data model | Relational schema, ownership/enrollment, version history, provenance and task/work-session representation |
| Document processing | Parser, storage, OCR scope, job lifecycle, retry and idempotency design |
| Entity reconciliation | Matching algorithm, source authority and conflict resolution rules |
| AI implementation | Providers/models, prompt schemas, confidence treatment and evaluation datasets |
| Classification | Final task taxonomy, label policy and baseline classifier |
| Adaptive decomposition | Hierarchy depth, competency thresholds and evidence rules |
| Scheduling | Solver, planning horizons, objective normalization and weights, infeasibility explanations |
| Feedback | Signal-by-signal release sequencing, consent/retention details and personalization methodology |
| Energy-aware scheduling | Whether to formally add SO-10; PD-007 already approves energy/productivity feedback as a signal |
| Integrations | Whether Google Calendar is included in v0.3; provider permissions and synchronization |
| Operations | Cloud topology, managed database choice, operating budget, deployment and monitoring setup |
| Future institutional features | Official course authority and enrollment verification, professor permissions, sharing and aggregation |

Make decisions when needed for the next implementation slice. Record significant technical choices as ADRs with context, options, trade-offs and consequences.

## 9. Engineering delivery approach

Build incrementally: design → implement → test → review → document → repeat. The maintainer is the primary developer; technical mentoring emphasizes understanding and independent implementation rather than copying an entire generated application.

### 9.1 Immediate implementation backlog

Proposed initial order for v0.0, assuming the Git repository and README already exist:

| Priority | Work item | Completion evidence |
| --- | --- | --- |
| P0 | Add this PRD and establish repository layout | PRD committed; intended application and documentation paths agreed |
| P0 | Establish Python environment and dependency management | Reproducible setup with dependencies declared |
| P0 | Initialize FastAPI application | Application runs locally and exposes a basic health endpoint |
| P0 | Establish Docker Compose and PostgreSQL | Local services start reproducibly; application can establish database connectivity |
| P0 | Establish initial tests and code-quality checks | Basic tests pass; checks documented and runnable |
| P0 | Document setup and commit the working foundation | Another developer can follow the documented setup |
| P1 | Establish CI pipeline and migration workflow | Automated checks and reproducible migration execution |
| P1 | Design the first academic domain slice | Reviewed relational model and acceptance criteria for accounts/semesters/courses |

This is an initial sequence, not a final ticket-level backlog or guarantee of completion within a single session. Repository contents and development environment have not yet been inspected.

### 9.2 Definition of done

An implementation task is complete when its acceptance criteria are met, relevant tests and applicable lint/type checks pass, authorization and security implications are reviewed, documentation is updated as necessary, and changes are committed to version control. Release-level checks also include deployment and operational readiness appropriate to that release.

## 10. Product decision register

All 15 product decisions were approved on December 1, 2026. Initial product discovery is closed; implementation discoveries may motivate documented changes.

| ID | Approved decision | Scope / consequence |
| --- | --- | --- |
| PD-001 | Progressive autonomy | Human-in-the-loop initially; future automation explicitly opt-in, transparent and reversible where possible |
| PD-002 | Individual-first, collaboration-ready | Individual MVP first; future teams and professor supervision must remain architecturally supported |
| PD-003 | Hybrid course ownership | Independent personal courses plus future official professor-managed offerings |
| PD-004 | Syllabus extraction | 15 fields, including rubrics, learning objectives and lecture/tutorial schedules; evidence and uncertainty retained |
| PD-005 | Intelligent task decomposition | 14 attributes; task classification into reusable categories and types |
| PD-006 | Scheduling and optimization | Seven hard constraints and nine soft objectives; infeasibility reported explicitly |
| PD-007 | Progress tracking and feedback | Six lifecycle states and 16 feedback signals, including grades and energy/productivity |
| PD-008 | Non-functional requirements | All 30 requirements and provisional engineering quality targets |
| PD-009 | Progressive onboarding | Minimal initial setup, guided value delivery and just-in-time information requests |
| PD-010 | Incremental global planning | One unified plan based on known coursework with explicit incomplete-information indicators |
| PD-011 | Provisional academic planning | Label estimated dates separately; revise when confirmed requirements become available |
| PD-012 | Intelligent document reconciliation | Match assessments, detect changes, preserve evidence and obtain confirmation for consequential updates |
| PD-013 | Adaptive task decomposition | Personalize granularity with sufficient competency evidence; standardized fallback otherwise |
| PD-014 | Advanced skill profiling and allocation | Hierarchical skill taxonomy and performance-/learning-oriented allocation deferred explicitly to v1.0 |
| PD-015 | Multi-horizon planning | Semester outlook, rolling workload forecast and detailed short-term execution in v0.3 |

## 11. Document maintenance

- **v0.1 — December 1, 2026:** consolidated initial discovery, 15 approved decisions, functional requirements, non-functional requirements, proposed acceptance criteria and initial engineering backlog.
- Update this PRD when approved product requirements change. Maintain implementation design and technical ADRs separately under `docs/architecture/`.
- The suggested repository location for this document is `docs/PRD.md`. The repository README remains the public-facing product and technical overview.
