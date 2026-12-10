import io
import json
import sys
import tarfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import install_cursor_plugins  # noqa: E402


def make_tarball_bytes(prefix: str, files: dict[str, str]) -> bytes:
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tf:
        for name, content in files.items():
            data = content.encode("utf-8")
            info = tarfile.TarInfo(name=f"{prefix}/{name}")
            info.size = len(data)
            tf.addfile(info, io.BytesIO(data))
    return buf.getvalue()


def catalog_for(name: str, **extra) -> dict:
    entry = {
        "name": name,
        "description": "test plugin",
        "version": "0.1.1",
        "source": f"plugins/{name}",
        "skills": ["wiki-router"],
        "agents": [],
        "git": {"url": "https://github.com/chewcorp/rgh-market", "path": f"plugins/{name}"},
    }
    entry.update(extra)
    return {"name": "rgh-plugins", "plugins": [entry]}


def test_install_from_local_repo_flattens_skills(tmp_path, monkeypatch):
    root = tmp_path / "market"
    plugin = root / "plugins" / "rgh-sme"
    skill = plugin / "skills" / "wiki-router"
    skill.mkdir(parents=True)
    (plugin / "plugin.json").write_text('{"name":"rgh-sme"}', encoding="utf-8")
    (skill / "SKILL.md").write_text("---\nname: wiki-router\ndescription: x\n---\n", encoding="utf-8")
    catalog_path = root / ".cursor-plugin" / "catalog.json"
    catalog_path.parent.mkdir(parents=True)
    catalog_path.write_text(json.dumps(catalog_for("rgh-sme")), encoding="utf-8")

    plugins_dir = tmp_path / "dest-plugins"
    skills_dir = tmp_path / "dest-skills"
    rc = install_cursor_plugins.main(
        [
            "--root",
            str(root),
            "--catalog",
            str(catalog_path),
            "--plugins-dir",
            str(plugins_dir),
            "--skills-dir",
            str(skills_dir),
            "rgh-sme",
        ]
    )
    assert rc == 0
    assert (plugins_dir / "rgh-sme" / "skills" / "wiki-router" / "SKILL.md").is_file()
    assert (plugins_dir / "rgh-sme" / ".cursor-plugin" / "plugin.json").is_file()
    assert (skills_dir / "rgh-sme" / "wiki-router" / "SKILL.md").is_file()


def test_install_from_github_tarball_subdir(tmp_path):
    tarball = make_tarball_bytes(
        "rgh-market-main",
        {
            "plugins/bundle-curator/plugin.json": '{"name":"bundle-curator"}',
            "plugins/bundle-curator/skills/curate/SKILL.md": "---\nname: curate\ndescription: x\n---\n",
        },
    )
    catalog = catalog_for(
        "bundle-curator",
        skills=["curate"],
        source="plugins/bundle-curator",
        git={"url": "https://github.com/chewcorp/rgh-market", "path": "plugins/bundle-curator"},
    )
    catalog_path = tmp_path / "catalog.json"
    catalog_path.write_text(json.dumps(catalog), encoding="utf-8")
    skills_dir = tmp_path / "skills"

    rc = install_cursor_plugins.main(
        [
            "--catalog",
            str(catalog_path),
            "--skills-dir",
            str(skills_dir),
            "--skills-only",
            "--tarball-url",
            "https://example.test/main.tar.gz",
            "bundle-curator",
        ],
        download=lambda url: tarball,
    )
    assert rc == 0
    assert (skills_dir / "bundle-curator" / "curate" / "SKILL.md").is_file()


def test_install_pinned_external_repo_fetches_its_tarball(tmp_path):
    sha = "54d187fe6c6c639b28569446df8a8c86b13ba1ac"
    tarball = make_tarball_bytes(
        f"bundle-curation-skills-{sha}",
        {"skills/curate/SKILL.md": "---\nname: curate\ndescription: x\n---\n"},
    )
    url = "https://github.com/chewcorp/bundle-curation-skills"
    catalog = catalog_for(
        "bundle-curator",
        source=url,
        git={"url": url, "ref": "v0.3.0", "sha": sha, "path": "."},
    )
    catalog_path = tmp_path / "catalog.json"
    catalog_path.write_text(json.dumps(catalog), encoding="utf-8")
    skills_dir = tmp_path / "skills"
    fetched = []

    rc = install_cursor_plugins.main(
        ["--catalog", str(catalog_path), "--skills-dir", str(skills_dir), "--skills-only", "bundle-curator"],
        download=lambda u: fetched.append(u) or tarball,
    )
    assert rc == 0
    assert fetched == [f"https://codeload.github.com/chewcorp/bundle-curation-skills/tar.gz/{sha}"]
    assert (skills_dir / "bundle-curator" / "curate" / "SKILL.md").is_file()


def test_list_and_unknown_plugin(tmp_path, capsys):
    catalog_path = tmp_path / "catalog.json"
    catalog_path.write_text(json.dumps(catalog_for("rgh-sme")), encoding="utf-8")

    assert install_cursor_plugins.main(["--catalog", str(catalog_path), "--list"]) == 0
    assert "rgh-sme" in capsys.readouterr().out

    assert (
        install_cursor_plugins.main(["--catalog", str(catalog_path), "does-not-exist"]) == 1
    )


def test_extract_rejects_path_escape(tmp_path):
    import pytest

    tarball = make_tarball_bytes("repo-sha", {"../evil.txt": "x", "ok.txt": "y"})
    with pytest.raises(SystemExit, match="escapes"):
        install_cursor_plugins.extract_git_subdir(tarball, ".", tmp_path / "dest")
    assert not (tmp_path / "evil.txt").exists()
