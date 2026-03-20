# Cursor Agent System vs Vibe Track/Atlas: Comparative Analysis

**Date:** 2026-03-20  
**Purpose:** Identify what Cursor does better that we can adopt

## Executive Summary

Cursor's agent system emphasizes **file-based, open-standard skills** and **safety-first interaction modes**, while Vibe Track/Atlas focuses on **centralized skill management** and **persistent autonomous agents**. Both approaches have strengths we can learn from.

---

## 1. Skill Management Architecture

### Cursor's Approach
- **File-based skills**: Skills stored as `SKILL.md` files in `.cursor/skills/` or `.agents/skills/`
- **Open standard**: Skills are markdown files, version-controllable, shareable via git
- **Local-first**: Skills live in the project/repo, not in a centralized database
- **No skill accumulation**: Skills don't persist across sessions unless committed to repo

### Vibe Track/Atlas Approach
- **Centralized database**: Skills stored in Vibe Track backend with UUIDs
- **Skill marketplace**: Discover and share skills across users/teams
- **Skill sets**: Curated collections (team, kevin, custom) with versioning
- **Persistent accumulation**: Skills persist across sessions automatically
- **Rich metadata**: Visibility (public/private), ownership, character counts

### What We Can Learn from Cursor
1. **File-based skills as backup/export**: Allow exporting skills to `.cursor/skills/` format for version control
2. **Git-friendly format**: Make skills easily version-controllable and reviewable in PRs
3. **Local development**: Support local skill development before publishing to marketplace

---

## 2. Agent Interaction Modes

### Cursor's Modes
- **Agent Mode**: Full access for complex tasks (build, refactor, fix bugs)
- **Plan Mode**: Design approach first with clarifying questions before execution
- **Ask Mode**: Read-only exploration, no code changes
- **Debug Mode**: Specialized for troubleshooting tricky bugs

### Vibe Track/Atlas Approach
- **Single autonomous mode**: Atlas runs continuously, making decisions autonomously
- **Heartbeat-based**: Periodic execution with detailed notifications
- **No explicit modes**: All capabilities available at all times

### What We Can Learn from Cursor
1. **Plan Mode**: Add a "planning phase" where Atlas proposes approach before executing
2. **Ask/Read-only mode**: Support read-only exploration for codebase understanding
3. **Mode switching**: Allow users to request specific modes (e.g., "analyze only, don't change code")

---

## 3. Safety & Recovery

### Cursor's Safety Features
- **Checkpoints**: Automatic snapshots before significant changes
- **Restore capability**: Roll back to previous checkpoint if agent goes wrong
- **Sandbox controls**: Configurable command execution settings

### Vibe Track/Atlas Approach
- **Git-based safety**: Changes committed to feature branches, can revert via git
- **PR workflow**: Changes reviewed before merge
- **No automatic checkpoints**: Relies on git history

### What We Can Learn from Cursor
1. **Pre-commit checkpoints**: Create git commits at key decision points, not just at end
2. **Restore UI**: Provide easy way to revert to previous checkpoint
3. **Sandbox controls**: Allow configuring which tools/commands Atlas can use per project

---

## 4. Skill Discovery & Sharing

### Cursor's Approach
- **Git-based sharing**: Share skills via repositories, forks, PRs
- **No marketplace**: Skills are discovered through community repos
- **Manual discovery**: Users must find repos with useful skills

### Vibe Track/Atlas Approach
- **Centralized marketplace**: Browse all published skills from all users
- **Search & discovery**: Find skills by keywords, tags, categories
- **Team sharing**: Share skills within teams via skill sets

### What We Can Learn from Cursor
1. **Git integration**: Allow skills to be imported from `.cursor/skills/` directories
2. **Community repos**: Support discovering skills from GitHub repos
3. **Hybrid approach**: Keep marketplace but also support file-based skill repos

---

## 5. Agent Instructions & Context

### Cursor's Approach
- **Project-level instructions**: `.cursorrules` or `.cursor/instructions.md` in each repo
- **Context via @ mentions**: Reference files, folders, code with @ syntax
- **Image attachments**: Can attach images for visual context
- **Voice input**: Support for voice prompts

### Vibe Track/Atlas Approach
- **Centralized instructions**: Massive instruction blocks in system prompts
- **Memory system**: Persistent key-value memory across sessions
- **Session mining**: Extract patterns from chat history to create skills
- **No @ mentions**: Relies on file paths and search

### What We Can Learn from Cursor
1. **@ mention syntax**: Support @file, @folder, @code references in prompts
2. **Project-level rules**: Allow `.atlasrules` or `.vibe-track/instructions.md` per project
3. **Image context**: Support attaching images for CV/document analysis tasks
4. **Voice input**: Consider voice for hands-free interaction

---

## 6. Tool & Capability Comparison

| Feature | Cursor | Vibe Track/Atlas |
|---------|--------|------------------|
| File editing | ✅ | ✅ |
| Terminal execution | ✅ (sandboxed) | ✅ (project_dir restricted) |
| Web search | ✅ | ✅ |
| Codebase search | ✅ (semantic) | ✅ (grep + semantic) |
| Browser control | ✅ | ❌ |
| Image generation | ✅ | ❌ |
| Image reading | ✅ | ✅ |
| Sub-agents | ❌ | ✅ |
| Skill marketplace | ❌ | ✅ |
| Persistent memory | ❌ | ✅ |
| Background execution | ❌ | ✅ (heartbeat-based) |
| Multi-channel notifications | ❌ | ✅ (email + Lark) |

### What We Can Learn from Cursor
1. **Browser control**: Add browser automation for testing web apps
2. **Image generation**: Support generating diagrams/charts from code
3. **Sandbox controls**: More granular control over what commands can run

---

## 7. Key Insights & Recommendations

### Strengths of Cursor We Should Adopt

1. **File-based skills for version control**
   - Export skills to `.cursor/skills/` format
   - Allow importing skills from git repos
   - Make skills reviewable in PRs

2. **Plan Mode before execution**
   - Add "planning phase" where Atlas proposes approach
   - User can approve/modify before execution
   - Reduces wasted work on wrong approaches

3. **Checkpoint/restore system**
   - Create git commits at key decision points
   - Provide easy restore UI
   - Better safety for autonomous agents

4. **@ mention syntax**
   - Support @file, @folder, @code references
   - More intuitive than file paths
   - Better context injection

5. **Multiple interaction modes**
   - Ask mode for read-only exploration
   - Debug mode for troubleshooting
   - Plan mode for complex tasks

### Strengths We Should Keep

1. **Centralized skill marketplace** - Cursor lacks this, it's a major advantage
2. **Persistent autonomous agents** - Cursor is interactive, we have autonomous
3. **Skill accumulation** - Our skills persist and improve over time
4. **Multi-channel notifications** - Email + Lark integration
5. **Sub-agent delegation** - Parallel work execution

---

## 8. Action Items

### High Priority
- [ ] Add Plan Mode: Atlas proposes approach before executing complex tasks
- [ ] Export skills to `.cursor/skills/` format for version control
- [ ] Support @ mention syntax for file/folder references
- [ ] Create checkpoint system with git commits at key points

### Medium Priority
- [ ] Add Ask/Read-only mode for codebase exploration
- [ ] Support importing skills from `.cursor/skills/` directories
- [ ] Add browser control tool for web testing
- [ ] Implement sandbox controls for command execution

### Low Priority
- [ ] Voice input support
- [ ] Image generation for diagrams
- [ ] Community skill repos discovery

---

## Conclusion

Cursor excels at **safety, local development, and user control**, while Vibe Track/Atlas excels at **autonomous operation, skill accumulation, and centralized management**. The ideal system combines both: file-based skills with marketplace backup, multiple interaction modes with autonomous operation, and checkpoint safety with persistent learning.

The biggest gap is **Plan Mode** - having Atlas propose its approach before executing would significantly reduce wasted work and improve user trust in autonomous agents.
