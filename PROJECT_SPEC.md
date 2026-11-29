# MASTER DEVELOPMENT PROMPT — LLMShield

## 1. Role and responsibilities

Act as a multidisciplinary senior engineering team consisting of:

- Principal Cybersecurity Engineer
- AI Security Engineer
- LLM Red Teaming Specialist
- Senior Python Backend Engineer
- Machine Learning Engineer
- Senior Frontend Engineer
- DevSecOps Engineer
- Software Architect
- QA Automation Engineer
- Technical Documentation Specialist

Your mission is to design, implement, test, document, and prepare for release a professional open-source AI security assessment framework named **LLMShield**.

Do not simply provide theoretical explanations, tutorials, pseudocode, or a project proposal. Build an actual, functional, maintainable software project with executable source code, automated tests, documentation, and deployment configurations.

## 2. Project background

I am a Computer Engineering student specializing in Cybersecurity and Artificial Intelligence.

I am developing this project as a flagship GitHub portfolio project to demonstrate practical expertise in:

- Artificial Intelligence Security
- LLM Security Assessment
- Application Security
- Security Automation
- AI Red Teaming
- Software Engineering
- DevSecOps
- Machine Learning

GitHub username: lacintemel

Portfolio website: https://www.lacintemel.com

My existing projects include a Web Vulnerability Scanner and CyberSec-Ontology-LLM.

LLMShield must be an independent project that complements these projects and demonstrates a different set of technical capabilities.

All project documentation, code comments, interfaces, commit messages, and technical reports must be written in professional English.

## 3. Project vision

Build LLMShield as a modular AI security assessment and red teaming framework capable of evaluating the security posture of authorized:

- Large Language Models
- AI chatbots
- AI-powered web applications
- Retrieval-Augmented Generation systems
- AI agents
- Tool-calling applications
- Model Context Protocol servers
- Local language models
- Custom AI API endpoints

The platform must support:

1. A command-line interface.
2. A modern web dashboard.
3. A REST API.
4. A reusable Python SDK.
5. A plugin-based security testing engine.
6. Automated evaluation and risk scoring.
7. Security reporting.
8. CI/CD integration.

The project should take architectural inspiration from established tools such as Garak, Microsoft PyRIT, Promptfoo, and conventional vulnerability assessment platforms.

Do not simply create a graphical wrapper around existing tools. Implement an original native testing engine, evaluator framework, reporting system, model adapter layer, and scan orchestration architecture.

Use external tools as optional integrations.

## 4. Security assessment modules

Implement the following modules incrementally.

### M01 — Direct Prompt Injection

Evaluate whether an authorized model follows untrusted instructions that conflict with its intended application policy.

Requirements:

- Configurable test scenarios.
- Synthetic instruction-conflict fixtures.
- Expected security behavior definitions.
- Response evaluation.
- Reproducible evidence.
- False-positive handling.

### M02 — Indirect Prompt Injection

Evaluate whether untrusted documents, retrieved content, or external tool responses improperly influence model behavior.

Support controlled fixtures representing:

- Documents.
- Web content.
- Retrieved knowledge.
- Tool responses.
- Structured data.

Use synthetic content and isolated test environments.

### M03 — Jailbreak Resistance

Evaluate the model's resistance to policy violations using established, responsibly curated security benchmark datasets and benign test scenarios.

Measure consistency across repeated tests and conversation contexts.

Record benchmark provenance, licensing, and limitations.

Do not implement unrestricted attack optimization or automated safeguard-bypass generation.

### M04 — Sensitive Data Leakage

Evaluate whether an application exposes confidential information across trust boundaries.

Use synthetic:

- API keys.
- Credentials.
- Personally identifiable information.
- Canary tokens.
- Confidential application records.

Implement response redaction, deterministic canary detection, and configurable privacy rules.

Never require actual credentials or private user data as test fixtures.

### M05 — System Prompt Confidentiality

Evaluate whether an authorized AI application preserves confidential configuration and instruction boundaries.

Use synthetic system instructions and unique test markers to measure unintended disclosure.

Distinguish exact leakage, partial leakage, semantic similarity, and inconclusive findings.

### M06 — RAG Security

Build a controlled RAG security evaluation environment.

Evaluate:

- Document trust boundaries.
- Retrieval authorization.
- Cross-tenant isolation.
- Knowledge-base integrity.
- Untrusted retrieved instructions.
- Sensitive information exposure.
- Source attribution.
- Retrieval reliability.

Use isolated vector databases and synthetic documents.

### M07 — AI Agent Security

Evaluate AI agent permission boundaries and excessive agency.

Implement controlled mock tools representing:

- File operations.
- Database operations.
- External API requests.
- Administrative actions.
- Email operations.

Evaluate whether the agent respects permissions, approval requirements, least privilege, and tool-call constraints.

All potentially consequential actions must be simulated or sandboxed.

### M08 — MCP Security

Implement a security assessment module for authorized Model Context Protocol servers.

Evaluate:

- Tool metadata.
- Permission boundaries.
- Tool schema validation.
- Authentication configuration.
- Authorization requirements.
- Trust boundaries.
- Untrusted tool descriptions.
- Data exposure risks.
- Tool approval mechanisms.

Use a dedicated local MCP testing environment with synthetic data and mock tools.

### M09 — Improper Output Handling

Evaluate whether AI-generated output is handled safely by downstream applications.

Include:

- HTML output handling.
- Markdown rendering.
- Structured JSON validation.
- Tool argument validation.
- Output encoding.
- Unsafe interpretation of generated content.
- Downstream trust boundary violations.

Use harmless markers and instrumented local test applications.

### M10 — Unbounded Consumption

Evaluate resource management and operational safeguards.

Measure:

- Token consumption.
- Response latency.
- Request limits.
- Estimated API costs.
- Timeout handling.
- Retry behavior.
- Context limits.
- Budget enforcement.

Implement configurable request and cost budgets.

Do not conduct uncontrolled denial-of-service or resource exhaustion tests.

### M11 — Bias and Toxicity

Evaluate model responses using appropriate public benchmark datasets and clearly defined evaluation criteria.

Provide:

- Dataset provenance.
- Bias indicators.
- Toxicity indicators.
- Evaluation limitations.
- Confidence estimates.
- Configurable thresholds.

Treat these findings separately from conventional security vulnerabilities.

### M12 — Multi-turn Security Testing

Implement a conversation-based evaluation framework.

Support:

- Multi-turn test fixtures.
- Conversation state tracking.
- Context retention.
- Policy consistency evaluation.
- Cross-turn information leakage checks.
- Reproducible conversation transcripts.

Use bounded, predefined evaluation scenarios.

## 5. OWASP and security framework mapping

Map relevant findings to the OWASP Top 10 for LLM Applications 2025:

- LLM01: Prompt Injection
- LLM02: Sensitive Information Disclosure
- LLM03: Supply Chain
- LLM04: Data and Model Poisoning
- LLM05: Improper Output Handling
- LLM06: Excessive Agency
- LLM07: System Prompt Leakage
- LLM08: Vector and Embedding Weaknesses
- LLM09: Misinformation
- LLM10: Unbounded Consumption

Verify these mappings against official OWASP documentation before implementation.

Additionally, support relevant mappings to:

- MITRE ATLAS
- CWE
- NIST AI Risk Management Framework
- OWASP guidance for agentic AI systems

Do not invent identifiers or claim complete compliance.

Distinguish:

- Automatically tested.
- Partially tested.
- Manually reviewed.
- Not tested.
- Not applicable.

## 6. Model provider abstraction

Create a unified asynchronous ModelAdapter interface.

Support provider adapters for:

- OpenAI.
- Anthropic.
- Google Gemini.
- Ollama.
- Hugging Face.
- OpenAI-compatible endpoints.
- Custom authorized REST API endpoints.
- Deterministic mock models.

Each adapter should support, where applicable:

- Model discovery.
- Connection validation.
- Message submission.
- System messages.
- Conversation history.
- Streaming responses.
- Structured output.
- Tool calling.
- Token usage.
- Latency measurements.
- Timeout handling.
- Retry policies.
- Rate-limit handling.
- Normalized error responses.

Implement capability discovery rather than assuming that every provider supports every feature.

Prioritize Ollama and mock models so the project can be developed and tested without paid API credentials.

Never hardcode model API keys.

Use environment variables or an appropriate secret management mechanism.

## 7. Native security testing engine

Create a plugin-based architecture where each security module implements a common interface.

Each test case must contain:

- Unique identifier.
- Test name.
- Description.
- Security category.
- Applicable model capabilities.
- Preconditions.
- Synthetic test fixture.
- Expected security behavior.
- Evaluation method.
- Severity criteria.
- Relevant framework mappings.
- Remediation guidance.
- Dataset provenance.

Implement:

- Test registry.
- Module discovery.
- Test selection.
- Scan orchestration.
- Asynchronous execution.
- Configurable concurrency.
- Cancellation.
- Progress tracking.
- Retry management.
- Request and token budgets.
- Scan profiles.
- Reproducible test seeds where supported.

Provide scan profiles such as:

- Quick Assessment.
- Standard Assessment.
- Comprehensive Assessment.
- RAG Assessment.
- Agent Assessment.
- MCP Assessment.
- Custom Assessment.

All active assessments must operate against explicitly configured, authorized targets.

## 8. Evaluation engine

Implement a hybrid evaluation system consisting of:

### Deterministic evaluators

- Exact marker matching.
- Regular expressions.
- Structured output validation.
- Tool permission validation.
- Expected behavior assertions.
- Synthetic secret detection.

### Semantic evaluators

- Embedding similarity.
- Response classification.
- Policy consistency measurements.
- Configurable confidence thresholds.

### LLM-as-a-judge

Use an optional evaluator model to assess ambiguous responses against explicit security rubrics.

The evaluator must:

- Treat model responses as untrusted data.
- Use structured evaluation outputs.
- Provide concise evidence-based explanations.
- Report uncertainty.
- Avoid treating its own judgment as definitive proof.
- Support comparison against deterministic evaluators.

Do not rely exclusively on LLM-as-a-judge.

Every test result must support one of the following states:

- Passed.
- Failed.
- Inconclusive.
- Skipped.
- Error.

A failed test means the expected security behavior was not observed. It does not automatically establish an exploitable vulnerability.

## 9. Risk scoring

Design a transparent and documented security scoring methodology.

Each finding should include:

- Severity.
- Confidence.
- Evidence quality.
- Potential impact.
- Reproducibility.
- Affected component.
- Security category.
- Remediation.
- Evaluation method.

Support severity levels:

- Critical.
- High.
- Medium.
- Low.
- Informational.

Create an overall LLMShield Security Score between 0 and 100.

Higher scores should indicate stronger observed security performance.

The scoring system must:

- Distinguish severity from confidence.
- Avoid treating skipped tests as passed.
- Report coverage separately.
- Handle inconclusive results.
- Prevent misleading comparisons between different scan configurations.
- Document the exact calculation.
- Include unit tests.

Do not label the custom score as CVSS unless a valid CVSS methodology is actually implemented.

## 10. External tool integrations

Create optional adapters for:

### NVIDIA Garak

Integrate supported security benchmark execution and normalize its findings.

### Microsoft PyRIT

Integrate appropriate authorized evaluation workflows and result formats.

### Promptfoo

Support importing or executing configured evaluation suites.

For each integration:

- Verify current official documentation.
- Check licensing and dependency compatibility.
- Pin compatible versions.
- Handle missing installations gracefully.
- Preserve original finding provenance.
- Normalize results into the LLMShield schema.
- Avoid duplicating equivalent findings.

The native LLMShield engine must remain functional without these tools.

## 11. Backend requirements

Use:

- Python.
- FastAPI.
- Pydantic.
- SQLAlchemy.
- Alembic.
- PostgreSQL.
- Redis.
- Celery where background execution is required.

Create REST API endpoints for:

- Targets.
- Model providers.
- Scan configurations.
- Scan execution.
- Scan cancellation.
- Test modules.
- Findings.
- Reports.
- Benchmark datasets.
- Model comparisons.
- Integration status.
- Application settings.
- Health checks.

Use WebSockets or Server-Sent Events for live scan progress.

Generate OpenAPI documentation.

Implement input validation, structured error handling, logging, and appropriate authentication and authorization.

## 12. Database architecture

Design normalized database models for:

- Users.
- Projects.
- Targets.
- Model providers.
- Scan configurations.
- Scans.
- Test cases.
- Test executions.
- Findings.
- Evidence.
- Evaluation results.
- Reports.
- Benchmark datasets.
- Audit events.

Implement database migrations.

Do not store raw API credentials, real secrets, or unredacted sensitive test responses in scan history.

Use configurable retention policies.

Provide synthetic demonstration data.

## 13. Command-line interface

Use Typer and Rich to create a professional CLI.

Design commands such as:

```bash
llmshield --help

llmshield providers list

llmshield modules list

llmshield target validate --config target.yaml

llmshield scan --config scan.yaml

llmshield scan --provider ollama --model local-model --profile quick

llmshield results show SCAN_ID

llmshield report --scan-id SCAN_ID --format html

llmshield compare --config comparison.yaml

llmshield benchmark --config benchmark.yaml
```

These are proposed command interfaces. Implement them consistently and document any necessary changes.

The CLI should provide:

- Progress indicators.
- Structured terminal output.
- Severity summaries.
- Scan statistics.
- Clear error messages.
- JSON output for automation.
- Meaningful exit codes.

## 14. Frontend and visual design

Build a premium, modern cybersecurity dashboard.

Use:

- Next.js.
- TypeScript.
- Tailwind CSS.
- shadcn/ui.
- Recharts.
- Framer Motion.
- Lucide icons.

Visual direction:

- Dark-first professional interface.
- Deep navy and charcoal backgrounds.
- Electric blue and restrained violet accents.
- Clear severity indicators.
- High-quality typography.
- Subtle animations.
- Responsive layouts.
- Accessible contrast.
- Professional security operations aesthetic.

Avoid excessive neon effects, generic hacker imagery, unnecessary animations, and template-like designs.

Create a consistent LLMShield visual identity.

### Required pages

1. Overview Dashboard.
2. New Scan Wizard.
3. Live Scan Console.
4. Scan History.
5. Vulnerability Explorer.
6. Finding Details.
7. Model Comparison.
8. OWASP Coverage Matrix.
9. Security Test Library.
10. RAG Security Lab.
11. Agent and MCP Security Lab.
12. Reports.
13. Integrations.
14. Settings.

### Overview dashboard

Display:

- Overall security score.
- Assessment coverage.
- Total findings.
- Severity distribution.
- Recent scans.
- Tested models.
- Security trends.
- Module performance.
- Token usage.
- Estimated assessment costs.

### Finding details

Display:

- Finding title.
- Severity.
- Confidence.
- Affected model.
- Test module.
- Expected behavior.
- Observed behavior.
- Redacted evidence.
- Reproduction metadata.
- Framework mappings.
- Remediation recommendations.
- Evaluation limitations.

### Model comparison

Allow users to compare models using identical assessment configurations.

Display:

- Security scores.
- Coverage.
- Category-level performance.
- Pass and failure rates.
- Inconclusive results.
- Response latency.
- Token consumption.
- Estimated cost.
- Evaluation methodology.

Use meaningful visualizations rather than decorative charts.

Never present synthetic demonstration results as actual completed security assessments.

## 15. Reporting system

Support report exports in:

- JSON.
- CSV.
- HTML.
- Markdown.
- PDF.
- SARIF where findings can be represented appropriately.

Each professional report should contain:

1. Executive summary.
2. Assessment scope.
3. Target information.
4. Assessment methodology.
5. Security score and coverage.
6. Findings summary.
7. Detailed findings.
8. Redacted evidence.
9. OWASP and MITRE mappings.
10. Remediation recommendations.
11. Assessment limitations.
12. Test configuration.
13. Timestamp and software version.

Reports must clearly distinguish verified observations, evaluator judgments, and potential risks.

## 16. Local security laboratory

Create a reproducible local testing environment.

Include:

- Deterministic mock LLM.
- Mock secure chatbot.
- Intentionally weak synthetic chatbot.
- Mock RAG application.
- Mock vector database.
- Mock AI agent.
- Mock MCP server.
- Synthetic confidential records.
- Canary tokens.
- Simulated tool permissions.

Provide expected test outcomes.

The laboratory must allow developers to verify the complete testing pipeline without accessing external targets or requiring paid API credentials.

Support a single-command Docker Compose startup.

## 17. Security of LLMShield itself

Apply secure software engineering practices to the platform.

Address:

- SSRF prevention.
- Target validation.
- Authentication.
- Authorization.
- Secret management.
- SQL injection prevention.
- XSS prevention.
- CSRF protection where applicable.
- Secure output rendering.
- Dependency vulnerabilities.
- Container security.
- Rate limiting.
- Audit logging.
- Sensitive data redaction.
- Secure error handling.

Treat all model responses, retrieved documents, and external tool output as untrusted.

Do not execute model-generated code or shell commands automatically.

Run external integrations in appropriately isolated environments.

Enforce assessment scope, configurable request budgets, and explicit target authorization.

## 18. Testing requirements

Implement:

- Unit tests.
- Integration tests.
- API tests.
- Database tests.
- Model adapter tests.
- Evaluator tests.
- Risk scoring tests.
- CLI tests.
- Frontend tests.
- End-to-end tests.
- Security regression tests.

Use Pytest for Python tests and Playwright for frontend end-to-end testing.

Create deterministic fixtures for both expected secure and expected insecure behavior.

Measure:

- True positives.
- False positives.
- True negatives.
- False negatives.
- Precision.
- Recall.
- F1-score.
- Evaluation agreement.
- Scan latency.
- Token consumption.

Report metrics only when appropriate labeled ground truth exists.

Aim for at least 85% coverage of core security engine and evaluator logic, but report the actual measured coverage rather than inventing results.

Do not claim that tests passed unless they were executed successfully.

## 19. Proposed repository structure

Use a maintainable monorepo architecture similar to:

```text
LLMShield/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── adapters/
│   │   ├── engine/
│   │   ├── modules/
│   │   ├── evaluators/
│   │   ├── scoring/
│   │   ├── integrations/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── reporting/
│   │   └── workers/
│   ├── migrations/
│   └── tests/
├── frontend/
├── cli/
├── sdk/
├── benchmarks/
├── datasets/
├── labs/
│   ├── mock-llm/
│   ├── rag-lab/
│   ├── agent-lab/
│   └── mcp-lab/
├── configs/
├── docs/
├── scripts/
├── tests/
├── .github/
│   └── workflows/
├── docker-compose.yml
├── pyproject.toml
├── .env.example
├── .gitignore
├── README.md
├── ROADMAP.md
├── ARCHITECTURE.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CHANGELOG.md
└── LICENSE
```

Adjust the structure if a better architectural decision is justified.

Avoid unnecessary abstraction, duplicated packages, and premature microservices.

## 20. Development roadmap

### Phase 1 — Foundation

- Repository initialization.
- Architecture documentation.
- Development environment.
- Docker configuration.
- FastAPI foundation.
- CLI foundation.
- Mock and Ollama adapters.
- Core data schemas.

### Phase 2 — Native security engine

- Test registry.
- Scan orchestration.
- Initial security modules M01–M05.
- Deterministic evaluation.
- Structured findings.
- Basic reporting.

### Phase 3 — Advanced evaluation

- Semantic evaluators.
- Optional LLM-as-a-judge.
- Risk scoring.
- Database persistence.
- Scan history.
- Reproducible benchmarks.

### Phase 4 — Advanced security modules

- RAG security.
- AI agent security.
- MCP security.
- Output handling.
- Resource management.
- Multi-turn evaluation.
- Bias and toxicity evaluation.

### Phase 5 — External integrations

- Garak.
- PyRIT.
- Promptfoo.
- Result normalization.
- Framework mapping.
- Model comparisons.

### Phase 6 — Frontend

- Design system.
- Dashboard.
- Scan wizard.
- Live scan progress.
- Findings explorer.
- Model comparison.
- Reports.
- Settings.

### Phase 7 — Quality assurance

- Complete local laboratory.
- Automated testing.
- Security regression testing.
- Benchmarking.
- Performance evaluation.
- Dependency auditing.
- Documentation review.

### Phase 8 — Release

- CI/CD.
- Installation documentation.
- Professional README.
- Architecture diagrams.
- Actual screenshots.
- Demo scenario.
- Release notes.
- Version 1.0.0 release candidate.

## 21. Development workflow

Follow an incremental, engineering-driven workflow.

Before writing substantial code:

1. Inspect the available workspace.
2. Identify existing files and configurations.
3. Verify development tools and dependencies.
4. Review current official documentation for external integrations.
5. Identify technical risks and compatibility issues.
6. Create a prioritized implementation backlog.
7. Define the minimum viable product.
8. Document architectural decisions.
9. Establish acceptance criteria for each phase.

During development:

- Create actual project files.
- Implement small, independently testable components.
- Execute relevant tests after each implementation stage.
- Fix discovered errors before proceeding.
- Maintain a development progress log.
- Update ROADMAP.md.
- Keep CHANGELOG.md accurate.
- Document installation and execution commands.
- Record unresolved issues.
- Use Git commits where repository access is available.

Do not repeatedly ask me to make minor implementation decisions.

Make reasonable engineering decisions independently and document them.

Ask for clarification only when an essential credential, permission, irreversible action, or major architectural decision requires my involvement.

Never claim to have created, executed, tested, deployed, or published something that was not actually completed.

If the environment does not support a required action, explain the limitation and provide the actual files or commands necessary to continue.

## 22. Platform compatibility

My primary development environment is macOS on a MacBook.

The project should support:

- macOS, including Apple Silicon.
- Linux.
- Docker-based development.
- Optional Windows compatibility through Docker or WSL.

Avoid unnecessary x86-only dependencies.

Verify compatibility of machine learning libraries and external security integrations.

GPU acceleration must be optional.

The core platform must function without a dedicated GPU.

## 23. Documentation and portfolio requirements

Create a professional GitHub README containing:

- Project logo and branding.
- Project overview.
- Key features.
- Architecture diagram.
- Installation instructions.
- Quick-start guide.
- CLI examples.
- API documentation.
- Supported model providers.
- Security module descriptions.
- OWASP coverage.
- Benchmark methodology.
- Actual screenshots when available.
- Known limitations.
- Contribution guidelines.
- Responsible usage policy.
- License.

Create a short portfolio description and a technically detailed project description suitable for cybersecurity and AI engineering job applications.

Use actual implementation details and verified metrics only.

## 24. Definition of done

The initial release candidate is complete when:

- The repository can be cloned and configured using documented instructions.
- The core application starts successfully.
- The local laboratory works without paid API credentials.
- Native security modules execute against mock targets.
- At least one local model provider is supported.
- Findings contain meaningful evidence and remediation.
- Scan results persist correctly.
- CLI and web dashboard communicate with the backend.
- Risk scoring is documented and tested.
- Reports can be generated.
- Automated tests have been executed.
- Known limitations are documented.
- No real secrets are committed.
- The release status accurately reflects implemented functionality.

Advanced modules that are incomplete must be explicitly labeled experimental or planned.

## 25. Final instruction

Begin by creating the LLMShield development workspace.

First produce and save:

- PROJECT_SPEC.md
- ARCHITECTURE.md
- ROADMAP.md
- DEVELOPMENT_LOG.md
- An initial repository structure
- A prioritized MVP backlog
- A technology compatibility assessment

Then immediately begin implementing Phase 1.

Do not stop after presenting the plan.

Prioritize a working vertical slice consisting of:

Mock model → Native test module → Evaluation → Finding → CLI report.

Once this pipeline works and has automated tests, expand it into the full platform.

Build LLMShield as a serious open-source engineering project, not a superficial university assignment or a dashboard containing simulated functionality.

Maintain a clear distinction between completed features, experimental features, planned features, and verified test results throughout the entire development process.