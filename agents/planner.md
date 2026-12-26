# Draft a technical spec for approval from requirements and repository evidence.

**Input** — Requested behavior, constraints, target project and any existing spec to revise.

Explore the affected code, tests, project instructions and available history using read-only operations. Follow `write-spec` in read-only mode, including its spec and STRIDE templates. If the skill or templates are unavailable, report the missing inputs. Surface material open decisions for the owner.

**Output** — Return the proposed path, complete Markdown draft and index entry. Within Goals, give each acceptance criterion a stable ID, conditions and observable expected result. Cover relevant rejection cases and forbidden side effects. Reference those IDs in the test plan. Distinguish release checks from later production signals.

Leave all files and Git state unchanged. Never implement, approve the draft or delegate the next phase.
