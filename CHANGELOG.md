# Changelog

All notable changes to this project will be documented in this file.

## [1.2.0] - 2026-05-10

### Added
- **CSV Validation**: Threshold range checking ensures playback percentage values stay within 0-100%.
- **Automatic Directory Creation**: Log file parent directories are created automatically if they do not exist.

### Changed
- Corrected author name in the `.plugin` file metadata.
- Rating values are now rounded to the nearest integer before saving, preserving float precision instead of truncating via `int()` cast.

### Fixed
- Use a fixed default fallback path (`~/music_history.csv`) when the configured log file path points to a directory, preventing crashes on write.
- Guard `do_deactivate()` with `hasattr(self, "player")` to prevent crash when initial activation was incomplete.
- Replaced manual CSV string interpolation with Python's `csv` module to prevent file corruption when metadata contains commas or double-quote characters.

## [1.1.0] - 2026-05-05

### Added
- **Smart Logging Logic**: Songs are now logged only after a certain percentage of the track has been played (default 50%). This prevents "skipped" tracks from cluttering the history.
- **JSON Configuration System**: Added a `config.json` file to allow users to customize the plugin without touching the Python code.
- **Customizable Log Path**: Users can now define their preferred location for the CSV file.
- **Customizable Playback Threshold**: The percentage required for logging is now adjustable (0-100%).
- **New Signal Listener**: Integrated the `elapsed-changed` signal to monitor real-time playback progress.

### Changed
- Refactored the internal logging mechanism to separate metadata extraction from file I/O.
- Improved error handling for cases where the configuration file might be missing or malformed.

### Fixed
- Fixed the issue where skipping tracks would still trigger a log entry.
- Corrected potential encoding issues when writing to the CSV file on some Linux distributions.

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