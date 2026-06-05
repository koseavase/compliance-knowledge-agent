# Failure Mode Register

## Purpose
Document potential failure modes, their impact, causes, and mitigation strategies. Required for regulatory compliance review.

---

## CRITICAL FAILURES

### 1. **Regulatory Misstatement**
| Aspect | Details |
|--------|---------|
| **Description** | AI generates incorrect compliance guidance that violates regulation |
| **Impact** | CRITICAL - Regulatory violation, financial penalty, reputational damage |
| **Likelihood** | Low (mitigated by reranker + human review) |
| **Risk Rating** | CRITICAL |
| **Root Causes** | - Hallucinated policy interpretation; - Incorrect context retrieval; - Outdated policy documents; - Insufficient reranker calibration |
| **Detection** | Golden set evaluation (RAGAS faithfulness); Compliance officer review; External audit |
| **Mitigation** | - RAGAS faithfulness ≥0.90 gating; - Zone 2/3 human approval for interpretations; - Monthly policy document audit; - External regulatory review quarterly |
| **Recovery** | - Immediate notification to compliance; - Query history audit; - Policy correction; - Customer notification if needed |

---

### 2. **Citation Fabrication**
| Aspect | Details |
|--------|---------|
| **Description** | System provides citations to documents/sections that don't exist |
| **Impact** | CRITICAL - User relies on non-existent policy, regulatory risk |
| **Likelihood** | Very Low (verified retrieval + human review) |
| **Risk Rating** | CRITICAL |
| **Root Causes** | - Hallucination in Gemini; - Vector DB corruption; - Chunking metadata loss; - Reranker misalignment |
| **Detection** | Citation verification in approval process; Random audit sampling; User complaint |
| **Mitigation** | - Citation verification in Zone 2/3 approval; - Automated citation validation (check source doc); - Vector DB integrity checks; - Metadata validation on load |
| **Recovery** | - Reject response with explanation; - Flag for escalation; - Update documentation/audit trail; - Rerank all recent queries with same source |

---

### 3. **Multi-Jurisdiction Conflict**
| Aspect | Details |
|--------|---------|
| **Description** | System provides answer valid in one jurisdiction but violates another jurisdiction |
| **Impact** | HIGH - Regulatory violation in unintended jurisdiction |
| **Likelihood** | Medium (without explicit jurisdiction routing) |
| **Risk Rating** | HIGH |
| **Root Causes** | - Jurisdiction parameter missing; - Policy jurisdiction tags incomplete; - Conflicting policies in corpus; - User confusion on scope |
| **Detection** | Jurisdiction conflict detection in retrieval; Manual review for cross-border queries; Audit log analysis |
| **Mitigation** | - Mandatory jurisdiction parameter in query; - Jurisdiction-aware reranking; - Explicit Zone 2 routing for multi-jurisdiction; - Policy tagging audit |
| **Recovery** | - Provide jurisdiction-specific answer; - Escalate to legal if conflict irresolvable; - Document decision rationale |

---

## HIGH-RISK FAILURES

### 4. **Vector DB Connection Loss**
| Aspect | Details |
|--------|---------|
| **Description** | Cannot retrieve relevant documents due to DB unavailability |
| **Impact** | HIGH - Service unavailability, zero-confidence answers |
| **Likelihood** | Low (managed service, rare outages) |
| **Risk Rating** | HIGH |
| **Root Causes** | - Pinecone service outage; - Network connectivity issue; - Invalid API credentials; - Quota exceeded |
| **Detection** | Connection test on startup; Automated health checks; Circuit breaker monitoring |
| **Mitigation** | - Connection retry with exponential backoff; - Fallback to Weaviate if configured; - Circuit breaker pattern (fail fast); - Pre-flight validation of credentials |
| **Recovery** | - Manual failover to secondary DB; - Notify admin; - Return degraded response (cached results); - Auto-retry when service restores |

---

### 5. **Gemini API Rate Limit**
| Aspect | Details |
|--------|---------|
| **Description** | Exceeds Gemini API rate limits, answers cannot be generated |
| **Impact** | HIGH - Query processing delays, degraded UX |
| **Likelihood** | Medium (during peak hours) |
| **Risk Rating** | HIGH |
| **Root Causes** | - Unexpected traffic spike; - Insufficient rate limit quota; - Inefficient prompt engineering; - Batch processing errors |
| **Detection** | Rate limit headers in API response; Queue depth monitoring; Latency spike detection |
| **Mitigation** | - Queue management with priority routing; - Rate limit headers monitoring; - Exponential backoff with jitter; - Upgrade quota if sustained growth |
| **Recovery** | - Queue query for later processing; - Return cached similar answer if available; - Notify user of delay; - Process queue when limits reset |

---

### 6. **Low Confidence Spiral**
| Aspect | Details |
|--------|---------|
| **Description** | Confidence scores consistently < 0.75, most queries escalated, system unusable |
| **Impact** | HIGH - System becomes ineffective, compliance team overwhelmed |
| **Likelihood** | Medium (if calibration incorrect) |
| **Risk Rating** | HIGH |
| **Root Causes** | - Reranker not calibrated; - Embedding model mismatch; - Document quality poor; - Golden set not representative |
| **Detection** | Confidence distribution analysis; Escalation rate > 20%; Golden set score < 0.90 |
| **Mitigation** | - Initial reranker calibration on golden set; - Embedding model validation; - Document quality audit; - Regular RAGAS evaluation; - Dynamic threshold adjustment |
| **Recovery** | - Reranker recalibration; - Embedding model update; - Document corpus refresh; - Confidence threshold adjustment |

---

## MEDIUM-RISK FAILURES

### 7. **Approval Bottleneck**
| Aspect | Details |
|--------|---------|
| **Description** | Zone 2 approval queue grows unbounded, SLA violated |
| **Impact** | MEDIUM - User frustration, missed compliance deadlines |
| **Likelihood** | Medium (without proper staffing) |
| **Risk Rating** | MEDIUM |
| **Root Causes** | - Insufficient approver capacity; - Complex queries requiring deep review; - System misconfiguration sending too many to review; - Approver unavailability |
| **Detection** | Queue depth monitoring; SLA tracking; Approval time trending |
| **Mitigation** | - Escalation runbook when queue > 50; - Training for approvers to speed decisions; - Dynamic routing (easy → auto-approve); - Staffing plan for peak load |
| **Recovery** | - Activate backup approvers; - Temporary threshold adjustment; - Batch processing simple queries; - Communicate delay to users |

---

### 8. **Outdated Policy Corpus**
| Aspect | Details |
|--------|---------|
| **Description** | Policy documents not updated when new regulations issued |
| **Impact** | MEDIUM - Answers based on outdated policy, compliance risk |
| **Likelihood** | Low with process controls |
| **Risk Rating** | MEDIUM |
| **Root Causes** | - Policy ingestion process breakdown; - Regulatory bulletin not identified; - Manual update process delayed; - No automatic refresh |
| **Detection** | Policy freshness audit (date comparison); Regulatory tracking gaps; User feedback |
| **Mitigation** | - Automated regulatory bulletin ingestion; - Monthly policy corpus audit; - Change log with effective dates; - Deprecation warnings for old policies; - External compliance calendar integration |
| **Recovery** | - Emergency corpus update; - Issue correction notice to users; - Audit affected queries; - Update retention procedure |

---

### 9. **Reranker Model Drift**
| Aspect | Details |
|--------|---------|
| **Description** | Reranker scores become miscalibrated, relevant docs ranked lower |
| **Impact** | MEDIUM - Reduced retrieval quality, lower RAGAS scores |
| **Likelihood** | Low with periodic retraining |
| **Risk Rating** | MEDIUM |
| **Root Causes** | - Model outdated; - Query distribution changed; - Semantic drift in domain; - Model version mismatch |
| **Detection** | RAGAS metric degradation; Golden set performance drop; Relevance feedback analysis |
| **Mitigation** | - Periodic reranker retraining (quarterly); - Query feedback loop; - A/B testing new models; - Monitor precision metric continuously |
| **Recovery** | - Revert to previous reranker version; - Retrain on updated data; - Gradual rollout of new model |

---

## LOW-RISK FAILURES

### 10. **Query Timeout**
| Aspect | Details |
|--------|---------|
| **Description** | End-to-end query processing exceeds timeout (>5s) |
| **Impact** | LOW - Minor UX impact, can retry |
| **Likelihood** | Low with optimizations |
| **Risk Rating** | LOW |
| **Root Causes** | - Large context retrieval; - Slow vector search; - Gemini API latency; - Network issues |
| **Detection** | Latency monitoring; Timeout event logs; User complaint patterns |
| **Mitigation** | - Timeout settings (5s default); - Async processing; - Query result caching; - Batch vector search optimization |
| **Recovery** | - Return timeout error; - User can retry; - Async result delivery via webhook |

---

### 11. **Embedding Generation Failure**
| Aspect | Details |
|--------|---------|
| **Description** | HuggingFace embedding model fails or returns invalid embedding |
| **Impact** | LOW - Can fallback to BM25 search |
| **Likelihood** | Very Low |
| **Risk Rating** | LOW |
| **Root Causes** | - Model loading error; - Out of memory; - Invalid input text |
| **Detection** | Exception handling; Model health check |
| **Mitigation** | - Error handling + retry; - Fallback to BM25 search; - Model version pinning; - Memory limits |
| **Recovery** | - Use fallback search; - Log error for analysis; - Auto-restart embeddings service |

---

### 12. **User Authentication Failure**
| Aspect | Details |
|--------|---------|
| **Description** | Approver credentials invalid or session expired |
| **Impact** | LOW - User must re-authenticate |
| **Likelihood** | Low |
| **Risk Rating** | LOW |
| **Root Causes** | - Session timeout; - Credential expiration; - Directory service outage |
| **Detection** | 401 Unauthorized responses; Session tracking |
| **Mitigation** | - Session timeout warnings; - Automatic re-authentication; - Directory service integration |
| **Recovery** | - Redirect to login; - Clear instructions for re-auth |

---

## Failure Mode Summary

| Mode | Risk | Status | SLA Recovery |
|------|------|--------|--------------|
| Regulatory Misstatement | CRITICAL | Monitored | <24h |
| Citation Fabrication | CRITICAL | Monitored | <24h |
| Multi-Jurisdiction Conflict | HIGH | Monitored | <4h |
| Vector DB Failure | HIGH | Monitored | <1h |
| Gemini Rate Limit | HIGH | Monitored | <4h |
| Low Confidence Spiral | HIGH | Monitored | <1d |
| Approval Bottleneck | MEDIUM | Monitored | <4h |
| Outdated Corpus | MEDIUM | Monitored | <24h |
| Reranker Drift | MEDIUM | Monitored | <2d |
| Query Timeout | LOW | Monitored | <1m |
| Embedding Failure | LOW | Monitored | <5m |
| Auth Failure | LOW | Monitored | <1m |

---

## Monitoring & Response

### Real-Time Monitoring
```
Health Dashboard
├─ Vector DB: Connected/Disconnected
├─ Gemini API: Rate limit usage
├─ RAGAS Metrics: Current scores
├─ Approval Queue: Depth + SLA status
├─ Confidence Distribution: Percentage in each zone
└─ Error Rate: % failed queries
```

### Response Playbooks
Each failure mode has:
1. Detection mechanism
2. Alert threshold
3. Immediate response
4. Recovery steps
5. Post-incident review

### Monthly Review
- Analyze any failures that occurred
- Update thresholds based on data
- Train team on new failure modes
- Update playbooks

