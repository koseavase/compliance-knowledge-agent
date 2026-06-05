# ADR-001: Hierarchical Chunking Strategy

## Status
ACCEPTED

## Context
The compliance policy corpus contains documents with structured hierarchies (sections, subsections, policy statements). Traditional fixed-size chunking loses this structure, making context retrieval less effective.

## Decision
Implement hierarchical chunking that preserves document structure while maintaining semantic coherence.

## Rationale
1. **Better Context**: Preserves policy relationships and hierarchy
2. **Improved Retrieval**: Reranker can leverage structural signals
3. **Higher Faithfulness**: Maintains policy intent across chunks
4. **Easier Citation**: Structure enables precise policy reference

## Implementation
- Split by sections (H1 → H3 level)
- Within sections, chunk by sentence with overlap
- Store hierarchy metadata with chunks
- Preserve effective dates and jurisdiction in metadata

## Consequences
- Slightly more complex chunking logic
- Better RAGAS faithfulness scores
- Improved citation accuracy
- Minimal performance impact

---

# ADR-002: Pinecone as Primary Vector Database

## Status
ACCEPTED

## Context
Choice between Pinecone (managed), Weaviate (self-hosted), and Milvus (open-source).

## Decision
Use Pinecone as primary with Weaviate as fallback option.

## Rationale
1. **Managed Service**: No operational overhead
2. **Scalability**: Handles 4,200+ documents easily
3. **Metadata Filtering**: Essential for jurisdiction queries
4. **Cost**: Predictable pricing for compliance workloads
5. **Compliance**: Enterprise-grade SLA

## Implementation
- Abstract vector DB behind `VectorDBManager` interface
- Support Pinecone and Weaviate implementations
- Query metadata by `jurisdiction`, `policy_type`, `effective_date`

## Consequences
- Dependency on external service
- Implement fallback to Weaviate if needed
- Monitor API usage and costs

---

# ADR-003: Gemini for Answer Generation

## Status
ACCEPTED

## Context
Need high-quality LLM for generating answers from policy context with citations.

## Decision
Use Google Gemini API (gemini-pro model).

## Rationale
1. **Citation Capability**: Strong at extracting and preserving sources
2. **Cost**: Competitive pricing vs. GPT-4
3. **Rate Limits**: Adequate for compliance use case
4. **Safety**: Built-in guardrails for financial domain
5. **Integration**: Langchain support

## Implementation
- Prompt engineering for citation formatting
- Batch processing for bulk queries
- Rate limit handling with exponential backoff

## Consequences
- API dependency (rate limits, availability)
- Prompt tuning required for compliance domain
- Need API key management strategy

---

# ADR-004: RAGAS Evaluation Framework

## Status
ACCEPTED

## Context
Need objective metrics to validate RAG quality before production deployment.

## Decision
Implement RAGAS (Retrieval-Augmented Generation Assessment) framework with golden evaluation set.

## Rationale
1. **Industry Standard**: RAGAS is established RAG metric suite
2. **Comprehensive**: Measures faithfulness, context recall, precision
3. **Faithfulness Requirement**: ≥0.90 required for regulatory compliance
4. **Golden Set**: 10 Q&A pairs provides baseline

## Implementation
- Load golden set from `data/evaluation/golden_set.json`
- Calculate faithfulness, context recall, precision
- Block production deployment if metrics < targets
- Continuous evaluation on new queries

## Consequences
- Requires golden set maintenance
- Compute overhead for metric calculation
- May require prompt refinement to reach 0.90 threshold

---

# ADR-005: Human-in-the-Loop Approval Architecture

## Status
ACCEPTED

## Context
Regulatory risk of AI-generated compliance advice requires human oversight.

## Decision
Implement three-tier approval zones based on confidence scores.

## Rationale
1. **Risk Mitigation**: Humans review high-risk answers
2. **Efficiency**: Auto-approve routine queries
3. **Auditability**: Clear decision chain for regulators
4. **Escalation**: Path for complex edge cases

## Zones
- **Zone 1 (Auto)**: Confidence ≥ 0.85, non-policy-boundary
- **Zone 2 (Review)**: Confidence 0.75-0.85, policy-boundary
- **Zone 3 (Escalate)**: Confidence < 0.75, novel scenarios

## Implementation
- Middleware checks confidence score
- Route to appropriate approval queue
- Audit log includes reviewer notes and decision time

## Consequences
- Operational overhead for human review queue
- Need SLA for approval turnaround
- Configuration flexibility for different risk profiles

---

# ADR-006: DDD Bounded Contexts

## Status
ACCEPTED

## Context
Compliance domain has distinct areas: Policies, Regulations, Audit findings.

## Decision
Organize domain into three DDD bounded contexts:
1. **Policy Context**: Internal policies and procedures
2. **Regulation Context**: External regulatory requirements
3. **Audit Context**: Audit findings and compliance logs

## Rationale
1. **Clear Boundaries**: Each context has distinct responsibility
2. **Independent Evolution**: Changes isolated to context
3. **Team Scalability**: Different teams can own contexts
4. **Testing**: Easier unit testing with clear interfaces

## Implementation
- Separate domain models per context
- Repository interfaces per context
- Anti-corruption layers for context communication

## Consequences
- More code structure to maintain
- Need to manage cross-context queries
- Better long-term maintainability

---

For more decisions, see individual ADR files.
