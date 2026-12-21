# Changelog

## [Unreleased]

### Fixed

- The tidy-up pass converted and deleted every video in the output folder, and deleted every `.part` file, also those
  that the script did not make. After a download it now touches only the files of the export. `--normalize-only` touches
  only names that start with six digits and an underscore, as in `000123_name.gif`.

## [1.1.1] - 00:49 CET 20-12-2026

### Changed

- The project is now under the MIT licence.
- The README shows how to get the favourites export from Discord, every option and a sample run.

## [1.1.0] - 16:02 CEST 22-08-2026

<!-- TODO(user): list the changes; the v1.1.0 tag has no release notes. -->

[1.1.1]: https://github.com/MattFor/download-favourite-discord-gifs/releases/tag/v1.1.1
[1.1.0]: https://github.com/MattFor/download-favourite-discord-gifs/releases/tag/v1.1.0
