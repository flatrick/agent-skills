---
name: temp-jdk
description: Get a temporary JDK of a specific version under /tmp/java/<version>/ when the system JDK is wrong for a build (e.g. Gradle refusing a too-new Java). Use instead of installing a JDK system-wide.
---

# Temporary JDK

Use this when a Java/Kotlin build needs a JDK version the machine doesn't have.
For example, Gradle 8.x fails on JDK 27 with a bare `What went wrong: 27`.
Never install a JDK system-wide for this.

## Steps

1. Pick the version. Gradle's supported-runtime table decides it. Take the newest LTS the wrapper accepts: 21 for Gradle 8.5+, 17 for older versions.
   A build's `jvmToolchain(N)` is the compile target, and a newer runtime satisfies it if toolchain auto-detection finds it via `JAVA_HOME`.
2. Fetch it, or reuse an earlier download:
   ```bash
   JAVA_HOME=$(python3 -I ~/.claude/skills/temp-jdk/fetch_jdk.py 21)
   ```
   The script prints the JDK home under `/tmp/java/21/`.
   It downloads Eclipse Temurin from the Adoptium API, checks the archive's SHA-256 against the published checksum, and unpacks it.
   It is idempotent, so a second run reuses the existing copy.
3. Point only the command at it, never the shell profile:
   ```bash
   JAVA_HOME="$JAVA_HOME" PATH="$JAVA_HOME/bin:$PATH" ./gradlew test &> .scratch/gradle-test-$(date +%Y%m%d-%H%M).log
   ```
   If an already-running Gradle daemon was started with the wrong JDK, Gradle starts a new one for the new `JAVA_HOME`. No action is needed.

## Notes

- `/tmp` is cleared on reboot. That is intended: the JDK is temporary, so rerun step 2.
- Linux only (x64 / aarch64). On another OS, say so instead of improvising.
- If the checksum check fails, stop and report it. Do not retry against a different mirror.
