---
id: default
name: Plan and build
version: 1
steps:
  - id: planning
    name: Planning
    agent: claude
    model: 'claude-sonnet-5-5[1m]'
    instructions: instructions/planning.md
    next-step-button:
      text: To implementation
      next-step-id: implementation
  - id: implementation
    name: Implementation
    agent: codex
    model: gpt-6-astra
    instructions: instructions/implementation.md
    next-step-button:
      text: To testing and PR
      next-step-id: testing_and_pr
  - id: testing_and_pr
    name: Testing and pull request
    agent: claude
    model: 'claude-sonnet-5-5[1m]'
    instructions: instructions/testing-and-pr.md
---
