# Options

`discord-gifs -h` prints the same list. `python download_gifs.py` takes the same options without an installation: it needs
`requests`.

| Option              | Default | What it does                                                    |
|---------------------|---------|-----------------------------------------------------------------|
| `-o`, `--out DIR`   | `gifs`  | Where to save the files                                         |
| `-j`, `--workers N` | `8`     | How many downloads to run in parallel                           |
| `--timeout SECONDS` | `60`    | Per-request timeout                                             |
| `--retries N`       | `2`     | Retries for temporary errors such as timeouts and rate limits   |
| `--fps N`           | `15`    | Frame rate for converted GIFs                                   |
| `--width PX`        | `0`     | Scale converted GIFs to this width, `0` keeps the original size |
| `--keep-video`      | off     | Keep MP4/WebM sources instead of converting them                |
| `--normalize-only`  | off     | Skip downloading, only tidy up an existing folder               |
| `--no-normalize`    | off     | Skip the tidy-up pass after downloading                         |
| `--limit N`         | `0`     | Only process the first N entries, useful for a trial run        |
| `--force`           | off     | Re-download entries even if they already exist                  |

Full-size GIFs converted from video get large. To save disk space, `--width 480` cuts the size a lot
for very little visible loss.

## Tidying up an existing folder

```bash
discord-gifs --normalize-only
```

This renames files that carry the wrong extension, converts leftover videos to GIF, and clears out interrupted
downloads. It runs automatically after every download unless `--no-normalize` is passed.

After a download it touches only the files of that export, so other files in the folder stay as they are.
`--normalize-only` has no export to compare with. It goes by the name and touches every file that starts with six digits
and an underscore, as in `000123_name.gif`.

## Dead and expired links

Discord signs the links to its own attachments, and each one works for about a day after the export. An expired link gets
no request: the summary counts it under `Expired links`. To get those GIFs, make a new export and run the command again
with the same folder. It fetches only what is missing.

A dead link is one that the other server no longer has (HTTP 404 and similar).

## File names

Each name starts with the place in the favourites, as in `000123_name.gif`, so the folder keeps their order. The
extension comes from the content of the file, not from the address.

## Use from Python

```python
import threading
from pathlib import Path

from download_gifs import Options, download

stop = threading.Event()  # stop.set() ends the run after the files in progress
stats = download(Path("favourites.json"), Path("gifs"), Options(width=480), on_event=print, stop=stop)
print(stats.downloaded, stats.expired, stats.dead)
```

`on_event` gets one `Event` for each entry: `index`, `total`, `source`, `status` (`saved`, `expired`, `dead` or
`failed`), `path` and `detail`. It is called from a worker thread. An export that cannot be read raises `ValueError`. The
function prints nothing: its messages go to the `download_gifs` logger.
