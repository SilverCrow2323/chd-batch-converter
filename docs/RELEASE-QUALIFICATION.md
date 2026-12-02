# CHD Batch Converter — Release Qualification

## Product boundary

CHD Batch Converter scans a user-selected folder, parses supported disc descriptors and invokes chdman. Conversion output is separate from source cleanup. Automatic source deletion is allowed only after successful conversion, unchanged-source signature verification and complete descriptor ownership analysis.

## Automated acceptance

- CUE, GDI, TOC and ISO parsers handle quoted filenames, spaces and Windows separators.
- Descriptor and referenced track paths reject symlink components, including a symlinked selected root.
- Output collisions and existing CHDs fail closed.
- Shared tracks are deleted only when every owning conversion succeeds.
- Sources modified after scan are preserved.
- Incomplete/playlist-backed layouts preserve their source set.
- Config is bounded, private and atomically replaced.
- Dry-run, package build and unit tests pass.

## Conversion qualification

Record chdman version, input format, exact source and output SHA-256, command line, exit code and post-conversion CHD verification. Test representative CUE/GDI/TOC/ISO images and multi-track/shared-track cases. A mocked converter or parser test is not a real CHD conversion.

## Desktop acceptance

Record Linux distribution, Python and curses versions, display dimensions, package hash and selected filesystem. Verify folder selection, preview, progress/cancellation, error recovery, output collision handling and optional cleanup confirmation on disposable copies only.

## Release blockers

- Any source or descriptor symlink followed outside the selected root.
- Source deletion after failed, skipped, incomplete or modified conversion.
- Existing output overwritten.
- Conversion success inferred without chdman and CHD verification.
- Missing package install/uninstall and desktop smoke evidence.

## Target

Target artifact: Linux desktop application/package. Existing v2.1.0 remains unchanged; no version bump or release is authorized until real chdman conversion and package smoke evidence are recorded.
