"""Regenerate the two profile cards and the bounded README section from public GitHub data."""
import json
import os
import subprocess
import time
from collections import Counter
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
USER = "TeRiRi-H"
PLUGINS = "langgenius/dify-official-plugins"
REPOS = (PLUGINS, "langgenius/dify-docs", "langgenius/dify")
BEGIN = "<!-- profile-stats:start -->"
END = "<!-- profile-stats:end -->"
DAY = timedelta(days=1)


def api(path, **params):
    endpoint = path + "?" + urlencode({"per_page": 100, **params})
    for attempt in range(3):
        try:
            raw = subprocess.check_output(["gh", "api", endpoint], timeout=60)
            return json.loads(raw)
        except (subprocess.SubprocessError, ValueError):
            if attempt == 2:
                raise
            time.sleep(5 * (attempt + 1))


def merged_prs(first, last):
    """Split date ranges before reaching GitHub Search's 1,000-result limit."""
    query = (f"is:pr is:merged is:public author:{USER} -user:{USER} "
             f"merged:{first}..{last}")
    found = {}
    page = 1
    expected = None
    while True:
        data = api("search/issues", q=query, page=page)
        if data["incomplete_results"]:
            raise ValueError("GitHub returned incomplete search results")
        if expected is None:
            expected = data["total_count"]
        if expected > 1000 and first < last:
            mid = first + (last - first) // 2
            return merged_prs(first, mid) + merged_prs(mid + DAY, last)
        if expected > 1000 or data["total_count"] != expected:
            raise ValueError("Unstable or truncated search results")
        for item in data["items"]:
            merged = date.fromisoformat(item["pull_request"]["merged_at"][:10])
            repo = item["repository_url"].split("/repos/")[1].lower()
            if (not first <= merged <= last or item["user"]["login"].lower() != USER.lower()
                    or repo.split("/")[0] == USER.lower() or item["id"] in found):
                raise ValueError("Unexpected or duplicate PR")
            found[item["id"]] = (repo, merged)
        if len(found) == expected:
            return list(found.values())
        if len(data["items"]) != 100 or page >= 10:
            raise ValueError("Missing PRs")
        page += 1


def commit_counts(first, last):
    """Group main-branch commits by linked author account, using UTC committer dates."""
    counts = Counter()
    seen = set()
    page = 1
    while True:
        rows = api(f"repos/{PLUGINS}/commits", sha="main", page=page,
                   since=f"{first}T00:00:00Z", until=f"{last}T23:59:59Z")
        if not isinstance(rows, list):
            raise ValueError("Expected a commit list")
        for row in rows:
            committed = date.fromisoformat(row["commit"]["committer"]["date"][:10])
            if row["sha"] in seen or not first <= committed <= last:
                raise ValueError("Duplicate or out-of-window commit")
            seen.add(row["sha"])
            if row["author"]:
                counts[row["author"]["login"].lower()] += 1
        if len(rows) < 100:
            return counts
        page += 1


@dataclass
class Stats:
    end: date
    repos: Counter
    daily: Counter
    commits: Counter
    plugin_prs: int

    @property
    def start(self):
        return self.end - 29 * DAY

    @property
    def mine(self):
        return self.commits[USER.lower()]

    @property
    def rank(self):
        if self.mine:
            return 1 + sum(n > self.mine for n in self.commits.values())
        return None

    @property
    def tied(self):
        return self.mine and list(self.commits.values()).count(self.mine) > 1

    @property
    def rank_text(self):
        if not self.rank:
            return "本期暂无排名"
        return ("并列" if self.tied else "") + f"第 {self.rank} 名"


def collect(end):
    first = end - 29 * DAY
    prs = merged_prs(date(2008, 1, 1), end)
    repos = Counter(repo for repo, _ in prs)
    # Known public contributions must be present even in a quiet 30-day window.
    if any(repos[repo] < minimum for repo, minimum in zip(REPOS, (28, 7, 1))):
        raise ValueError("Missing previously verified Dify contributions")
    daily = Counter(day for _, day in prs if day >= first)
    recent = sum(repo == PLUGINS and day >= first for repo, day in prs)
    return Stats(end, repos, daily, commit_counts(first, end), recent)


def card(stats, mobile):
    w, h = (460, 418) if mobile else (940, 218)
    mint, sub = "#65e8ce", "#b4c9df"
    total = sum(stats.repos.values())
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">',
        f'<title>{USER} · {total} merged PRs · Dify Official Plugins · {stats.start} – {stats.end} · {stats.rank_text} · 历史最佳 #1</title>',
        '<defs><linearGradient id="bg"><stop stop-color="#101d32"/><stop offset="1" stop-color="#112842"/></linearGradient>'
        '<linearGradient id="fill" x2="0" y2="1"><stop stop-color="#63e6cc" stop-opacity=".5"/>'
        '<stop offset="1" stop-color="#63e6cc" stop-opacity=".01"/></linearGradient></defs>',
        f'<rect width="{w}" height="{h}" rx="18" fill="url(#bg)"/>',
        '<g font-family="Segoe UI,Arial,Microsoft YaHei,sans-serif" fill="#f2f7ff">',
    ]

    def text(x, y, value, size=16, color="#f2f7ff", weight=500, anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
                   f'font-weight="{weight}" text-anchor="{anchor}">{value}</text>')

    text(26, 33, "MERGED PULL REQUESTS", 15, mint, 700)
    text(434, 33, stats.end, 16, sub, anchor="end")
    text(24, 92, total, min(56, 178 // len(str(total))), "#fff", 700)
    text(112 if total < 100 else 147, 86, "个上游 PR 已合并", 19)
    text(434, 86, f"{len(stats.repos)} 个仓库", 18, sub, anchor="end")
    recent = sum(stats.daily.values())
    n = 0
    points = []
    for i in range(30):
        n += stats.daily[stats.start + i * DAY]
        y = 166 - 62 * n / max(1, recent)
        points.append(f"{28 + 14*i},{y:.1f}")
    line = "M" + " L".join(points)
    svg.extend([
        '<path d="M28 167H434" stroke="#385472"/>',
        f'<path d="{line} V167 H28Z" fill="url(#fill)"/>',
        f'<path d="{line}" fill="none" stroke="{mint}" stroke-width="3.5" stroke-linejoin="round"/>',
        f'<circle cx="434" cy="{y:.1f}" r="5" fill="{mint}"/>',
    ])
    text(26, 193, stats.start.strftime("%m/%d"), 15, sub)
    text(230, 193, f"近 30 天累计合并  +{recent}", 17, mint, 600, "middle")
    text(434, 193, stats.end.strftime("%m/%d"), 15, sub, anchor="end")
    svg.append('<path d="M26 212H434" stroke="#385472"/><g transform="translate(0 211)">'
               if mobile else '<path d="M466 22V196" stroke="#385472"/><g transform="translate(480 0)">')
    text(26, 33, "DIFY OFFICIAL PLUGINS", 15, "#88c3ff", 700)
    text(434, 33, f"{stats.start:%m/%d} – {stats.end:%m/%d}", 16, sub, anchor="end")
    rank = f"#{stats.rank}" if stats.rank else "—"
    text(24, 91, rank, min(54, 140 // len(rank)), mint, 700)
    label = "近 30 天排名" if stats.rank else "近 30 天暂无排名"
    text(118, 67, label + ("（并列）" if stats.tied else ""), 20, weight=600)
    svg.append('<rect x="312" y="44" width="124" height="32" rx="16" fill="#403926"/>')
    text(374, 66, "历史最佳 #1", 17, "#ffda85", 700, "middle")
    text(118, 94, f"按 main 分支提交数 · {stats.mine} 次提交", 17, sub)
    maximum = max(stats.repos[repo] for repo in REPOS)
    for i, (repo, color) in enumerate(zip(REPOS, ("#72b6ff", "#68ddd0", "#c1a5ff"))):
        count = stats.repos[repo]
        y = 127 + i * 31
        text(26, y, repo.split("/")[1], 17, sub)
        svg.append(f'<rect x="195" y="{y-11}" width="165" height="10" rx="5" fill="#263f5b"/>'
                   f'<rect x="195" y="{y-11}" width="{165*count/maximum:.2f}" height="10" rx="4" fill="{color}"/>')
        text(434, y, f"{count} PR", 16, color, 700, "end")
    svg.append("</g></g></svg>")
    result = "\n".join(svg) + "\n"
    ElementTree.fromstring(result)
    return result

def section(stats):
    first, last = stats.start, stats.end
    plugins, docs, core = (stats.repos[key] for key in REPOS)
    commits = f"https://github.com/{PLUGINS}/commits/main/?since={first}&until={last}"
    prs = f"https://github.com/{PLUGINS}/pulls?q=is%3Apr+is%3Amerged+author%3A{USER}"
    best = "https://github.com/TeRiRi-H/TeRiRi-H/tree/37f06b27f4292a18b5d23e86032b4f8e6dd0683c#-open-source"
    rank = f"在 {len(stats.commits)} 位贡献者中排名 **{stats.rank_text}**" if stats.rank else stats.rank_text
    return f"""<a href="{prs}">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/dify-mobile.svg" />
    <img src="assets/dify.svg" width="100%" alt="截至 {last}，{len(stats.repos)} 个上游仓库合并了我的 {sum(stats.repos.values())} 个 PR。Dify 官方插件近 30 天按提交数统计，{stats.rank_text}，历史最佳 #1" />
  </picture>
</a>

### [Dify Official Plugins](https://github.com/{PLUGINS})

{first} 至 {last}（UTC），我在 Dify 官方插件仓库的 [main 分支]({commits}) 有 **{stats.mine} 次提交**，{rank}。同期合并了 [我的 {stats.plugin_prs} 个插件 PR]({prs}+merged%3A{first}..{last})。

[**历史最佳 #1**]({best}) · 2026-11-26 至 2026-12-25，按 30 天内的提交数统计。

截至 {last}，Dify 的三个仓库共合并了我的 **{plugins + docs + core} 个 PR**，其中官方插件 {plugins} 个、文档仓库 {docs} 个、主仓库 {core} 个。"""


def update(stats, root=ROOT):
    readme = root / "README.md"
    content = readme.read_text(encoding="utf-8")
    if content.count(BEGIN) != 1 or content.count(END) != 1 or content.index(BEGIN) > content.index(END):
        raise ValueError("Missing or ambiguous profile stats boundaries")
    before = content.split(BEGIN)[0]
    after = content.split(END)[1]
    files = {
        readme: before + BEGIN + "\n\n" + section(stats) + "\n\n" + END + after,
        root / "assets/dify.svg": card(stats, False),
        root / "assets/dify-mobile.svg": card(stats, True),
    }
    for path, data in files.items():
        path.write_bytes(data.encode("utf-8"))


if __name__ == "__main__":
    # Scheduled at midnight UTC: count 30 completed days. Manual runs include today.
    end = datetime.now(timezone.utc).date()
    if os.environ.get("GITHUB_EVENT_NAME") == "schedule":
        end -= DAY
    stats = collect(end)
    print(f"{stats.start}..{stats.end}: {sum(stats.repos.values())} merged PRs, "
          f"{stats.mine} Dify plugin commits, rank {stats.rank}/{len(stats.commits)}")
    update(stats)
