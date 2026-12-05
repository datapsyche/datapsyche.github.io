import json
import re
import shutil
from pathlib import Path

SRC_POSTS = Path("_posts")
SRC_NOTEBOOKS = Path("_notebooks")
DST_POSTS = Path("posts")


def convert_front_matter(text: str) -> str:
    """Normalize common fastpages front matter keys for Quarto."""
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.DOTALL)
    if not match:
        return text

    front, body = match.group(1), match.group(2)
    lines = []
    for line in front.splitlines():
        if line.startswith("badges:"):
            lines.append(line.replace("badges:", "categories:", 1))
        elif line.startswith("summary:"):
            lines.append(line.replace("summary:", "description:", 1))
        elif line.startswith("search_exclude:") or line.startswith("nb_path:"):
            continue
        else:
            lines.append(line)

    return f"---\n" + "\n".join(lines) + f"\n---\n\n{body.lstrip()}"


def convert_notebook_cell(source_lines: list[str]) -> list[str]:
    """Convert legacy fastpages cell flags into Quarto #| options."""
    if not source_lines:
        return source_lines

    first = source_lines[0].strip()
    rest = source_lines[1:]

    if first in {"#hide", "#collapse-hide"}:
        option = "#| echo: false\n"
    elif first == "#collapse-show":
        option = "#| code-fold: false\n"
    else:
        return source_lines

    # Avoid duplicating if already present
    if rest and rest[0].lstrip().startswith("#|"):
        return source_lines
    return [option] + rest


def migrate_markdown() -> None:
    if not SRC_POSTS.exists():
        return
    for md_file in SRC_POSTS.rglob("*.md"):
        target_dir = DST_POSTS / md_file.stem
        target_dir.mkdir(parents=True, exist_ok=True)
        converted = convert_front_matter(md_file.read_text(encoding="utf-8"))
        (target_dir / "index.md").write_text(converted, encoding="utf-8")


def migrate_notebooks() -> None:
    if not SRC_NOTEBOOKS.exists():
        return
    for nb_file in SRC_NOTEBOOKS.rglob("*.ipynb"):
        target_dir = DST_POSTS / nb_file.stem
        target_dir.mkdir(parents=True, exist_ok=True)

        nb = json.loads(nb_file.read_text(encoding="utf-8"))
        for cell in nb.get("cells", []):
            cell_type = cell.get("cell_type")
            src = cell.get("source", [])
            if isinstance(src, str):
                src = src.splitlines(keepends=True)

            if cell_type == "raw" and "".join(src).strip().startswith("---"):
                cell["source"] = [convert_front_matter("".join(src))]
            elif cell_type == "code":
                cell["source"] = convert_notebook_cell(src)

        (target_dir / "index.ipynb").write_text(
            json.dumps(nb, indent=1, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )


def migrate_images() -> None:
    src_images = Path("images")
    if src_images.exists():
        dst_images = DST_POSTS / "images"
        shutil.copytree(src_images, dst_images, dirs_exist_ok=True)


if __name__ == "__main__":
    DST_POSTS.mkdir(parents=True, exist_ok=True)
    migrate_markdown()
    migrate_notebooks()
    migrate_images()
    print("Migration complete. Review converted files in ./posts/")