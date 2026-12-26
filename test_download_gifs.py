import json
import time
import threading

import pytest

import download_gifs

VIDEO = b"\x00\x00\x00\x18ftypisom" + b"\x00" * 16
OTHERS = {
	"20240131_123456.mp4": VIDEO,
	"film.iso.part": b"x",
	"holiday.mp4": VIDEO,
}
OWN = {
	"000001_a.mp4": VIDEO,
	"000002_b.download": b"x",
	"000002_b.download.palette.png": b"x",
	"000003_c.gif.part": b"x",
}


@pytest.mark.parametrize("own", [None, {"000001_a", "000002_b", "000003_c"}])
def test_tidy_up_leaves_other_files_alone(tmp_path, monkeypatch, own):
	def convert(_video, gif, _fps, _width):
		gif.write_bytes(b"GIF89a")

	monkeypatch.setattr(download_gifs, "video_to_gif", convert)

	for name, data in {**OTHERS, **OWN}.items():
		(tmp_path / name).write_bytes(data)

	download_gifs.normalize_dir(tmp_path, download_gifs.Stats(), download_gifs.Options(), True, own)

	assert sorted(p.name for p in tmp_path.iterdir()) == sorted(["000001_a.gif", *OTHERS])


def test_with_an_export_a_name_that_only_looks_like_ours_is_left_alone(tmp_path):
	stray = tmp_path / "240131_clip.mp4"
	stray.write_bytes(VIDEO)

	download_gifs.normalize_dir(tmp_path, download_gifs.Stats(), download_gifs.Options(), True, {"000001_a"})

	assert stray.exists()


@pytest.fixture
def export(tmp_path, monkeypatch):
	"""An export with a live, an expired and a dead link, and the addresses that were asked for."""
	asked = []

	def fetch(_session, url, _referer, path, **_kwargs):
		asked.append(url)
		if "dead" in url:
			raise download_gifs.DeadLink("HTTP 404")
		path.write_bytes(b"GIF89a" + b"\x00" * 16)

	monkeypatch.setattr(download_gifs, "download_file", fetch)

	link = "https://media.discordapp.net/attachments/1/2/{}.gif?ex={:x}&is=1&hm=2"
	now = int(time.time())
	sources = [link.format("live", now + 3600), link.format("old", now - 3600), "https://example.com/dead.gif"]
	path = tmp_path / "export.json"
	path.write_text(json.dumps({f"https://example.com/{i}": {"src": s, "order": i} for i, s in enumerate(sources)}))
	return path, tmp_path / "gifs", asked


def test_download_reports_each_entry_and_does_not_ask_for_an_expired_link(export):
	path, out, asked = export
	events = []
	stats = download_gifs.download(path, out, on_event=events.append)

	assert sorted((e.index, e.status) for e in events) == [(1, "saved"), (2, "expired"), (3, "dead")]
	assert (stats.downloaded, stats.expired, stats.dead) == (1, 1, 1)
	assert not any("old" in url for url in asked)
	assert [p.name for p in out.iterdir()] == ["000000_0.gif"]
	assert download_gifs.download(path, out).skipped == 1


def test_stop_starts_no_new_entry(export):
	path, out, asked = export
	stop = threading.Event()
	stop.set()

	assert download_gifs.download(path, out, stop=stop).downloaded == 0
	assert asked == []


def test_an_interrupt_ends_the_queue(export):
	path, out, asked = export
	path.write_text(
		json.dumps({f"https://example.com/{i}": {"src": f"https://example.com/{i}.gif"} for i in range(200)})
	)

	def interrupt(_event):
		time.sleep(0.01)
		raise KeyboardInterrupt

	with pytest.raises(KeyboardInterrupt):
		download_gifs.download(path, out, download_gifs.Options(workers=1), interrupt)

	assert len(asked) < 200


@pytest.mark.parametrize("text", ["[]", "{}", "not json"])
def test_a_bad_export_is_a_value_error(tmp_path, text):
	path = tmp_path / "export.json"
	path.write_text(text)

	with pytest.raises(ValueError):
		download_gifs.download(path, tmp_path / "gifs")


@pytest.mark.parametrize("query", ["", "?ex=zz", "?ex=1"])
def test_only_a_signed_discord_link_expires(query):
	assert not download_gifs.is_expired(f"https://example.com/a.gif{query}")
	assert download_gifs.is_expired(f"https://cdn.discordapp.com/a.gif{query}") == (query == "?ex=1")
