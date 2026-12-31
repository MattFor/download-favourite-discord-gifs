# Download Favourite Discord GIFs

[![CI](https://github.com/MattFor/download-favourite-discord-gifs/actions/workflows/ci.yml/badge.svg)](https://github.com/MattFor/download-favourite-discord-gifs/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/download-favourite-discord-gifs)](https://pypi.org/project/download-favourite-discord-gifs/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![|](https://img.shields.io/badge/-6e7681?style=flat)
[![Discord](https://img.shields.io/badge/Discord-5865F2?logo=discord&logoColor=white)](https://discord.gg/T2yNra8A9x)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-FF5E5B?logo=kofi&logoColor=white)](https://ko-fi.com/mattfor)

Downloads the favourite GIFs of a Discord account from an exported list.

![Ten old loops land on a wall one by one, as the command saves them: running rats on a disc of 1833, a galloping horse, Jupiter, a trotting cat, a waltzing couple. The last frame shows all ten in motion](https://raw.githubusercontent.com/MattFor/download-favourite-discord-gifs/master/docs/images/showcase.webp)

Favourites live on other servers and disappear with them. One command puts them all in a folder, as real `.gif` files.

## Features

- Saves the whole list, eight files at a time. An export with 1,948 favourites is no problem.
- Turns MP4 and WebM sources, which most "GIFs" on Discord are, into `.gif` files with a palette of their own.
- Fetches only what is new on the next run, and starts again where an interrupted run stopped.
- Keeps the order of the favourites, and gives each file the extension that fits its content.
- Tells expired Discord links, dead links and network errors apart.
- Needs no login and no token: it reads an exported file.

## Install

```bash
pipx install download-favourite-discord-gifs
```

It needs Python 3.10 or newer. With `ffmpeg` on the `PATH`, it converts videos. Without it, it keeps them as they are.

## Usage

1. Open Discord in a browser and log in. Open the console of the developer tools with `Ctrl + Shift + I`.
2. Paste the [export snippet](https://gist.github.com/Davr1/af6a5806a3bf4b5b7dc18829029b42c2) and run it. If Discord blocks
   the paste, type `allow pasting` first.
3. Run the command on the same day, because Discord's own links expire:

```bash
discord-gifs discord-favorite-gifs.json              # save everything into gifs/
discord-gifs discord-favorite-gifs.json --limit 20   # a trial run
discord-gifs discord-favorite-gifs.json --width 480  # smaller GIFs from videos
discord-gifs --normalize-only -o old-gifs            # repair the names and types in a folder
```

[docs/options.md](https://github.com/MattFor/download-favourite-discord-gifs/blob/master/docs/options.md) has every option, the file names and the use from Python.

## Contributing

Bug reports and pull requests are welcome in the
[issues](https://github.com/MattFor/download-favourite-discord-gifs/issues).

## License

MIT, see [LICENSE](LICENSE). By [MattFor](https://github.com/MattFor).

The clips in the picture are in the public domain or CC0, from [Wikimedia Commons](https://commons.wikimedia.org) and [MDN](https://developer.mozilla.org).
