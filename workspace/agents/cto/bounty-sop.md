# Bounty Hunter SOP — Code Quality Checklist

## Before Every PR

### 1. Read First
- [ ] Read project README and contributor guidelines
- [ ] Read existing code in the same area to understand style
- [ ] Check `.scalafmt.conf` or equivalent for formatting rules
- [ ] Look at similar existing code in the codebase for patterns

### 2. Code Style
- [ ] Run project formatter (`sbt fmt`) — do NOT manually format
- [ ] Verify no duplicate comments introduced
- [ ] Verify no references to non-existent files/specs
- [ ] Ensure code is idiomatic (match surrounding code style)

### 3. Correctness
- [ ] Compile passes (`sbt compile` or project-specific command)
- [ ] Relevant tests pass (run targeted tests first, then broader suite)
- [ ] No obvious logic errors (trace through all code paths)
- [ ] Edge cases handled (null, empty, single-worker, all-workers-blocked)

### 4. Testing
Minimum required:
- `sbt compile` — always
- Relevant spec tests (Scheduler → RuntimeSpecJVM, BlockingSpec)
- `sbt fmt` — always, last step before commit

## ZIO-specific
```bash
cd /home/themachine/zio
JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64 /usr/local/bin/sbt "project coreJVM; fmt; compile"
JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64 /usr/local/bin/sbt "project coreTestsJVM; testOnly *.RuntimeSpecJVM"
JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64 /usr/local/bin/sbt "project coreTestsJVM; testOnly *.ZIOSpec"
```

## Git Push Fix (themachinehf token)
If 403 on push, fix git-credentials:
```
# ~/.git-credentials — must have themachinehf FIRST
https://themachinehf:{{SECRET}}@github.com
```
