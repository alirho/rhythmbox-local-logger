# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2026-05-04

### Added
- Initial release of the Local Music Logger plugin.
- Real-time logging of played tracks to `~/music_history.csv`.
- Support for capturing the following metadata:
  - Timestamp (Playback time)
  - Artist Name
  - Track Title
  - Album Name
  - Release Year
  - Track Number
  - User Rating (0-5 stars)
- Automatic CSV header generation on first run.
- UTF-8 encoding support for non-ASCII characters (e.g., Persian or special symbols).
- Integration with Rhythmbox's `playing-song-changed` signal.

### Changed
- Refactored code to use `shell.props.shell_player` for compatibility with modern Rhythmbox versions (GTK 3).

### Fixed
- Resolved `AttributeError: 'Shell' object has no attribute 'get_player_py'`.

*Note: This project's initial logic was structured with the help of Gemini AI.*