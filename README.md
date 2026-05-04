# Rhythmbox Local Music Logger

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat-square&logo=python)
![Rhythmbox](https://img.shields.io/badge/Rhythmbox-v3.0+-green?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

A lightweight, privacy-focused Rhythmbox plugin that logs your listening history to a local CSV file. 

Unlike the default Rhythmbox behavior which only stores the "Last Played" timestamp and "Play Count", this plugin records every single play event, allowing you to build a complete personal history of your music habits.

## Features
- **100% Offline:** No data leaves your machine. No account (like Last.fm) required.
- **Detailed Logs:** Saves Timestamp, Artist, Title, Album, Year, Track Number, and Rating.
- **Universal Format:** Exports to `~/music_history.csv`, which can be opened with Excel, LibreOffice Calc, or Python/Pandas.
- **Modern Compatibility:** Written in Python 3 for Rhythmbox v3.0+.

## Installation

1. **Create the plugins directory** (if it doesn't exist):
   ```bash
   mkdir -p ~/.local/share/rhythmbox/plugins
   ```

2. **Clone the repository**:
   ```bash
   git clone https://github.com/alirho/rhythmbox-local-logger.git
   ```

3. **Install the plugin**:
   Copy the `local_logger` folder to the Rhythmbox plugins directory:
   ```bash
   cp -r rhythmbox-local-logger/local_logger ~/.local/share/rhythmbox/plugins/
   ```

4. **Enable the Plugin**:
   - Open Rhythmbox.
   - Go to `Edit` > `Plugins`.
   - Find **Local Music Logger** in the list and check the box.

## Output Format
The data is saved in `~/music_history.csv` with the following structure:
`"Timestamp","Artist","Title","Album","Year","Track","Rating"`

## Technical Details
- **Language:** Python 3
- **Framework:** GTK+ 3.0 (GObject Introspection)
- **Architecture:** Event-driven (hooks into `playing-song-changed` signal)

## Development Note
The logic, architecture, and code for this plugin were developed with the assistance of **Gemini (Google's AI)** to ensure data privacy and local-first processing.

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
