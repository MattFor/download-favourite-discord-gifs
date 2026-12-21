import argparse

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

	args = argparse.Namespace(convert=True, fps=15, width=0)
	download_gifs.normalize_dir(tmp_path, download_gifs.Stats(), args, True, own)

	assert sorted(p.name for p in tmp_path.iterdir()) == sorted(["000001_a.gif", *OTHERS])


def test_with_an_export_a_name_that_only_looks_like_ours_is_left_alone(tmp_path):
	stray = tmp_path / "240131_clip.mp4"
	stray.write_bytes(VIDEO)

	args = argparse.Namespace(convert=True, fps=15, width=0)
	download_gifs.normalize_dir(tmp_path, download_gifs.Stats(), args, True, {"000001_a"})

	assert stray.exists()
