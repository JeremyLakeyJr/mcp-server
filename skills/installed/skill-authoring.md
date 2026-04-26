---
id: skill-authoring
name: Skill Authoring
version: 1.0.0
description: Draft, validate, and install new markdown-based skills.
capabilities:
  - gap-analysis
  - skill-authoring
  - self-extension
min_server_version: 0.1.0
---
Use this skill when the existing skill catalog does not cover the requested workflow.

1. Research the missing capability with the web tools if it depends on external knowledge.
2. Draft a skill document with YAML front matter and concise operational instructions.
3. Validate the markdown before installation.
4. Install the skill and leave it active unless there is a concrete reason not to.
5. If a new version regresses behavior, roll back to the latest backup.
