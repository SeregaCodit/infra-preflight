# Changelog

## 0.2.0

### Added

- Configuration schema 2.0.
- Backward-compatible schema 1.0 loading.
- Independent security policies.
- Automatic WSL package version discovery.
- Optional Windows resource discovery.
- Structured resource comparison tables.
- Diagnostic event statistics.
- Deployment assessment status.
- Terminal color support.
- External compatibility matrices.
- Preliminary NVIDIA CDI discovery.
- Project root launcher.
- Additional regression tests.

### Changed

- Improved hardware information formatting.
- Separated detected NVIDIA driver and CUDA baseline.
- Preserved external runtime configuration during builds.
- Isolated machine-specific configurations from release archives.

### Limitations

- Container execution is not tested.
- GPU passthrough is not tested.
- CUDA computation is not tested.
- CDI discovery does not establish Docker GPU access.

## 0.1.2

- Added diagnostic guidance.
- Added diagnostic code lookup.
- Added structured JSON recommendations.

## 0.1.1

- Corrected Docker API JSON field parsing.

## 0.1.0

- Initial portable Python release.
