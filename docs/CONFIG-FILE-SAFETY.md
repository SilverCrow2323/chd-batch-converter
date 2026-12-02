# Preference File Safety

CHD Batch Converter preferences are optional and must never be able to redirect writes outside the user's configuration directory.

The loader now refuses symlinked path components and ignores files larger than 16 KiB. The writer creates a unique temporary file with exclusive creation, no-follow semantics where supported and mode 0600, then atomically replaces the preferences file. Unsafe or read-only preferences do not stop the conversion UI.

Host tests cover a symlinked final file, oversized JSON and private atomic creation. They do not execute chdman or delete source disc images.
