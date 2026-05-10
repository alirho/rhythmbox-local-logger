# Rhythmbox Local Music Logger

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat-square&logo=python)
![Rhythmbox](https://img.shields.io/badge/Rhythmbox-v3.0+-green?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)
![AI](https://img.shields.io/badge/Built%20with-AI-blueviolet?style=flat-square)

A lightweight, privacy-focused Rhythmbox plugin that logs your listening history to a local CSV file. 

Unlike the default Rhythmbox behavior, this plugin records every play event after a customizable playback threshold, allowing you to build a complete personal history of your music habits.

## Features
- **Smart Logging:** Only logs tracks after they reach a specific playback percentage (e.g., 50%).
- **Customizable:** Easily change the log file path and playback threshold via a simple JSON config.
- **100% Offline:** No data leaves your machine. No account (like Last.fm) required.
- **Detailed Metadata:** Saves Timestamp, Artist, Title, Album, Year, Track Number, and Rating.
- **Universal Format:** Exports to CSV, compatible with Excel, LibreOffice Calc, or Python/Pandas.

## Installation

1. **Create the plugins directory**:
   ```bash
   mkdir -p ~/.local/share/rhythmbox/plugins
   ```

2. **Clone and Install**:
   ```bash
   git clone https://github.com/alirho/rhythmbox-local-logger.git
   cp -r rhythmbox-local-logger/local_logger ~/.local/share/rhythmbox/plugins/
   ```

3. **Enable the Plugin**:
   - Open Rhythmbox.
   - Go to `Edit` > `Plugins`.
   - Find **Local Music Logger** and check the box.

## Configuration
You can customize the plugin by editing the `config.json` file located in the plugin directory:
`~/.local/share/rhythmbox/plugins/local_logger/config.json`

| Key | Default | Description |
| :--- | :--- | :--- |
| `log_file_path` | `~/music_history.csv` | Where your logs are saved. |
| `playback_threshold_percent` | `50` | Logging happens after this % of the song is played. |

*Note: Restart Rhythmbox or toggle the plugin off and on to apply changes.*

## Output Format
The data is saved with the following structure:
`"Timestamp","Artist","Title","Album","Year","Track","Rating"`

## Technical Details
- **Language:** Python 3
- **Signals:** Hooks into `playing-song-changed` and `elapsed-changed`.
- **Architecture:** Local-first JSON configuration system.
- **Seek Behavior:** Once a track reaches the threshold and is logged, seeking backwards (e.g., rewinding to the beginning) will not re-trigger logging for that track. A new log entry is only created when a new track starts playing.

## Development Note
The logic, architecture, and code for this plugin were developed with the assistance of **Gemini (Google's AI)** to ensure data privacy and local-first processing.

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.