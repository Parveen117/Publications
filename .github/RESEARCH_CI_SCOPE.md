# Research-specific benchmark applicability

The Yang-Mills certified benchmark remains unchanged and runs in full on every push (including main), manual request, and pull request that touches any path outside the narrowly audited RH-only set. Its named CI job is retained even for an RH-only PR, where the step summary reports **not applicable; no Yang-Mills replay performed**. That status does not certify Yang-Mills. All independently applicable RH certificate workflows remain required by the existing merge policy.

The conservative scope classifier audits all changed paths against the exact PR base; missing base, shallow/missing ancestry, empty or undecodable diff, or an unrecognized path defaults to full benchmark. Rename detection is disabled to classify both old and new paths. The benchmark's Python commands, expected SHA pins, test arguments and dependency installation are not deleted or changed. The scope checker runs regression controls before every decision.

Audit base: 175640a51a5d20e56f7a59cc3df1abd0bcc677dc. Static inspection of 192 Yang-Mills benchmark Python files and 52 source-pin/manifest JSON files found no direct dependency on the narrow RH-only directories or index files; other source pins (including cross-domain dependencies) are outside the whitelist and continue to trigger full work. This is a conservative scope policy, not a claim that the projects lack mathematical relationships. Any future cross-domain dependency into an exempt path must remove that exemption before relying on it.

This change does not retroactively waive in-flight checks or alter any required-check settings. Its own workflow edit is outside the whitelist and must pass full CI before merging.
