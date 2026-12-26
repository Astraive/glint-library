# ADR 0001: Keep library sources in Git and publish immutable theme artifacts

- **Status:** Proposed (pending maintainer review)
- **Ticket:** [LIB-003](https://github.com/Astraive/glint-library/issues/20)
- **Prerequisites:** [LIB-002](https://github.com/Astraive/glint-library/issues/10), [SPK-011](https://github.com/Astraive/Glint/issues/70)
- **Upstream decision:** [Glint ADR 0019](https://github.com/Astraive/Glint/blob/3f887e3a803d42e09341830fa5ba3ac8f58cba82/docs/adr/0019-registry-index-and-prebuilt-artifact.md) (Accepted)

## Context

The official library needs a reviewable history of theme contributions without
adding another binary copy of every built surface and package to Git on each
release. Glint ADR 0019 already chooses discovery from a standalone registry
index and acquisition of one digest-verified, prebuilt `.glint` per package;
LIB-003 owns how the library stores those inputs and outputs.

The [SPK-011 report](https://github.com/Astraive/Glint/blob/3f887e3a803d42e09341830fa5ba3ac8f58cba82/docs/research/spikes/registry-performance.md)
measured synthetic catalogs with 1,000 and 10,000 entries, each with a distinct
high-entropy grayscale preview of more than 128 KiB. Each cell below is
received payload bytes and median milliseconds at 10,000 entries, from the
same three-trial, local-response-body experiment.

| Strategy | First list (Linux / Windows) | First acquisition (Linux / Windows) | Update (Linux / Windows) |
| --- | --- | --- | --- |
| Index + prebuilt artifact | 3,040,076 B; 20.720 / 22.216 ms | 132,175 B; 15.036 / 117.028 ms | 3,172,251 B; 33.711 / 139.941 ms |
| Git archive | 544,564 B; 129.917 / 151.356 ms | 132,262 B; 79.985 / 208.999 ms | 676,824 B; 220.641 / 370.198 ms |
| Filtered sparse Git | 1,975,314 B; 227.150 / 973.415 ms | 131,797 B; 86.403 / 597.015 ms | 545,117 B; 261.785 / 1227.226 ms |

At 1,000 entries, the raw index was 304,076 B and the selected artifact
132,174 B. At 10,000, the archive of the index was about 5.6 times smaller
than the raw index (544,564 B versus 3,040,076 B). Sparse Git reused unchanged
objects on update and received fewer bytes, but remained slower in the test.
The results use a Debian 13 hosted x86_64 machine and a Windows 11 hosted
Arm64 VM. They measure local payloads and elapsed time, not WAN wire bytes
or installed repository size. Acquisition ends at a verified candidate,
not theme installation or activation. Contribution history growth, real
network/CDN behavior, compressed and conditional index delivery, physical
hardware, and macOS were not measured.

## Decision

Choose **reviewable sources and metadata in Git, with separate immutable
prebuilt release artifacts**, from the first official catalog release:

1. Keep each theme's manifest, maintainable sources, necessary licensed
   source assets, provenance, and build inputs in Git. Keep curated collections
   and preview metadata/assets where needed for review and browsing, under
   the [catalog layout](../catalog/repository-layout.md). Avoid preserving
   generated surface builds, duplicate archive copies, and every release's
   binary output as Git history. Author-submitted built output may be reviewed
   and compared to a clean rebuild; that input is not a requirement to retain
   successive generated binaries in Git.
2. Publish the validated deterministic `.glint` produced from reviewed
   inputs as a version-specific release artifact outside Git history. Use
   distinct immutable release objects for distinct package versions; never
   silently replace a version's bytes. The generated index must identify the
   corresponding artifact and its SHA-256. On acquisition reject mismatched
   digest or package identity/version, and independently validate
   `glint.json`. The artifact must remain self-contained; library storage
   conventions do not alter the portable package format.
3. Generate the root `registry.json` rather than hand-edit it, and serve a
   standalone index. Browsing should not need a Git clone, package download,
   or preview download. Fetch previews separately when requested. Keep
   direct pinned Git theme sources and portable files independent of the
   library.
4. Start with one index, not shards. The 10,000-entry measurements above
   support this starting shape, not a production latency budget. Try
   compression and conditional refresh before considering sharding;
   their actual savings must be measured on the deployed host.

The artifact publication destination, generated root index assembly, retention
and revocation mechanisms, and specific relative path mapping remain
implementation work. In particular, the current
[draft registry schema](../../schemas/README.md) expects portable
registry-relative `path` and `preview` values, not arbitrary release URLs.
The generated index and its published origin must resolve those paths to the
selected artifact and preview. Do not emit an incompatible URL or silently
change schema semantics; coordinate any required contract change with
[CAT-002](https://github.com/Astraive/glint-library/issues/21),
[CAT-003](https://github.com/Astraive/glint-library/issues/22), and the
upstream registry implementation before publication.

## Sharding trigger and re-evaluation

Re-evaluate at catalog growth beyond the measured 10,000 entries or a
material regression in deployed measurements even below that size. Measure
raw and compressed index bytes, first-list and refresh latency, parse/peak
memory cost, cache-hit/miss behavior on intended hosts and representative
network conditions, and host/object limits and Git-history growth. First
test single-index compression and conditional delivery against the
applicable user experience and hosting budgets. Adopt shards only if the
measured single-index approach cannot meet those budgets and a measured
sharded alternative can; a change then needs a follow-up ADR defining the
index contract, cache behavior, and compatibility. No production thresholds
are claimed from three local trials.

## Alternatives considered

- Commit all built surfaces and each generated package to Git. This makes a
  package browsable in the repository but increases the amount of generated
  data accumulated in history as releases grow. It also offers no benefit to
  ADR 0019's acquisition path, which takes a prebuilt artifact, and would
  retain redundant binary outputs. The spike did not measure the magnitude
  of long-term Git-history growth.
- Keep source and metadata review in Git and publish prebuilt artifacts
  separately. Chosen: it avoids adding the generated release generations to
  Git and aligns both discovery and acquisition with ADR 0019.
- Shard immediately. Rejected for the initial catalog: there was no
  demonstrated need at 10,000 entries, and premature sharding adds contract,
  lookup, cache, and compatibility complexity.

## Consequences and scope

A release workflow will need to build and validate artifacts reproducibly
and generate truthful integrity metadata. Release storage and version
retention become explicit operational responsibilities instead of incidental
Git history. These are future implementation obligations, not proof that
catalog tooling or storage exists today.

No root index, artifact, theme, or workflow is added by this decision.
Licensing and contribution intake, schema changes, runtime, registry signing
and trust, and catalog release approval remain with their respective tickets.
The library remains an optional discovery channel, not a publishing gate.
