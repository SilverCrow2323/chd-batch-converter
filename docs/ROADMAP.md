# CHD Batch Converter — Project Roadmap

## Product boundary
Linux-first, standard-library Python terminal utility for batch conversion of CUE, GDI, TOC and ISO disc images into CHD using MAME chdman. The converter never deletes source files during conversion; source cleanup is a separate, opt-in, double-confirmed batch phase after successful conversion and CHD verification.

## Architecture and dependencies
- Scanner/parser: discovers descriptors and resolves track references within the selected library.
- Preview: validates source layout, output collisions, sidecars and output-path safety before conversion.
- Conversion: invokes the detected MAME chdman binary and verifies temporary output before publishing the final CHD.
- Cleanup: uses initial file signatures and ownership across the full batch to avoid deleting modified, shared, failed or playlist-backed sources.
- Runtime: Python 3.9+ standard library; MAME chdman required for actual conversion.

## Release phases
1. **Input integrity:** descriptor size/line budgets, safe path handling, complete track references and deterministic scanning.
2. **Preview safety:** output collisions, symlink rejection, existing-file preservation and ISO layout checks.
3. **Conversion integrity:** temporary output, chdman verify, cancellation and failure cleanup.
4. **Source cleanup:** initial/final file signatures, shared ownership and explicit double confirmation.
5. **Distribution:** Linux packaging, supported Python matrix, changelog and reproducible test evidence.

## Acceptance and release target
- Unit tests cover parser formats, source mutation, symlinks, output collisions, verification failures and cleanup ownership.
- A release candidate requires a real chdman conversion/verification matrix over representative CUE/GDI/TOC/ISO sources; fake backend tests are not real conversion evidence.
- Target: next 2.2.x maintenance candidate; version remains unchanged until real MAME conversion and package-install checks pass.
