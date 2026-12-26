# Changelog

## [1.2.0] - 23:20 CET 26-12-2026

### Added

- `pipx install download-favourite-discord-gifs` installs the `discord-gifs` command from PyPI.
- `download()` saves an export from another Python program, with an event for each file and a way to stop.

### Changed

- An expired Discord link gets no request. The summary counts these links and tells when a new export is needed.
- `requirements.txt` is gone: `pyproject.toml` lists what the script needs.

### Fixed

- Ctrl+C stops after the files in progress. Before, it went on until the whole list was saved.
- The tidy-up pass converted and deleted every video in the output folder, and deleted every `.part` file, also those
  that the script did not make. After a download it now touches only the files of the export. `--normalize-only` touches
  only names that start with six digits and an underscore, as in `000123_name.gif`.

## [1.1.1] - 00:49 CET 20-12-2026

### Changed

- The project is now under the MIT licence.
- The README shows how to get the favourites export from Discord, every option and a sample run.

## [1.1.0] - 16:02 CEST 22-08-2026

<!-- TODO(user): list the changes; the v1.1.0 tag has no release notes. -->

[1.2.0]: https://github.com/MattFor/download-favourite-discord-gifs/releases/tag/v1.2.0
[1.1.1]: https://github.com/MattFor/download-favourite-discord-gifs/releases/tag/v1.1.1
[1.1.0]: https://github.com/MattFor/download-favourite-discord-gifs/releases/tag/v1.1.0
