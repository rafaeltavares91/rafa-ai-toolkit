## Threat model

### Assets, actors and trust boundaries

Identify what needs protection, who can act on it and where data or authority crosses a boundary. Mark those boundaries with Mermaid subgraphs in the architecture diagram.

### STRIDE analysis

Consider each category. Replace the prompts with concrete scenarios and controls. Rate likelihood and impact as low, medium or high. Explain exclusions briefly.

| Category | Scenario | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- | --- |
| Spoofing | Who could impersonate a caller? | … | … | … |
| Tampering | Which inputs or records could be altered? | … | … | … |
| Repudiation | Which sensitive action might lack an audit trail? | … | … | … |
| Information disclosure | What could leak through responses, logs or caches? | … | … | … |
| Denial of service | Which operation could exhaust a shared resource? | … | … | … |
| Elevation of privilege | Where could a caller exceed their permissions? | … | … | … |

### Residual risks

Explain what remains after mitigation and which risks still need a decision.

### Secrets and personal data

Describe credential storage and rotation without including values. Trace personal data through processing, logs, storage, retention and deletion.
