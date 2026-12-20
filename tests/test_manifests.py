"""Plugin manifests stay loadable by Claude Code and agree on the version."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_marketplace_entry_loads_with_plugin_json():
    # With a .claude-plugin/plugin.json, an entry with "strict": false must not also set
    # components such as "skills": Claude Code refuses to load it (claude plugin validate).
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    assert (ROOT / ".claude-plugin/plugin.json").exists()
    for entry in market["plugins"]:
        if entry.get("strict") is False:
            assert not {"skills", "commands", "agents", "hooks", "mcpServers"} & entry.keys()


def test_versions_match():
    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())["version"]
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())["plugins"][0]["version"]
    skill = re.search(r'version:\s*"([^"]+)"', (ROOT / "skills/russodev-anime/SKILL.md").read_text()).group(1)
    changelog = re.search(r"## \[([^\]]+)\]", (ROOT / "CHANGELOG.md").read_text()).group(1)
    assert plugin == market == skill == changelog
