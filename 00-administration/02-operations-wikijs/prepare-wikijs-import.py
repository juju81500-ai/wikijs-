#!/usr/bin/env python3
"""Build and validate a Wiki.js 2.x Git-storage import tree."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import unicodedata
from dataclasses import dataclass, replace
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlsplit, urlunsplit


ROOT = Path(__file__).resolve().parents[2]
SOURCE_DIRECTORIES = (
    "00-cours-theoriques",
    "00-administration",
    "01-fiches-simples",
    "02-fiches-completes",
    "03-templates-machines",
    "04-questions-reponses",
    "05-hardening-ais-cyber",
    "06-documentation-ext",
    "07-documentation-logiciels",
)
CATEGORY_TITLES = {
    "00-cours-theoriques": "Cours theoriques",
    "00-administration": "Administration",
    "01-fiches-simples": "Fiches simples",
    "02-fiches-completes": "Fiches completes",
    "03-templates-machines": "Templates machines",
    "04-questions-reponses": "Questions et reponses",
    "05-hardening-ais-cyber": "Hardening AIS Cyber",
    "06-documentation-ext": "Documentation externe",
    "07-documentation-logiciels": "Documentation logiciels",
}
TAG_LINE = re.compile(r"(?im)^\s*[-*]?\s*\*\*Tags\*\*\s*:\s*(.*?)\s*$")
HEADING = re.compile(r"^#\s+(.+?)\s*#*\s*$")
FRONT_MATTER = re.compile(r"\A---\r?\n.*?\r?\n---(?:\r?\n|\Z)", re.DOTALL)
ROUTE_SEGMENT = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MARKDOWN_LINK = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)")


@dataclass(frozen=True)
class Page:
    route: str
    title: str
    description: str
    tags: tuple[str, ...]
    content: str
    source: str
    timestamp: str
    source_front_matter: str = ""


def slug(value: str) -> str:
    value = unicodedata.normalize("NFKD", value)
    value = value.encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", value)).strip("-") or "page"


def is_markdown(path: Path, text: str) -> bool:
    if path.name.lower().endswith(".md"):
        return True
    if path.name.startswith("."):
        return False
    sample = "\n".join(text.splitlines()[:60])
    return bool(re.search(r"(?m)^#\s+\S", sample) or TAG_LINE.search(sample))


def tags_from(text: str) -> tuple[str, ...]:
    match = TAG_LINE.search(text)
    if not match:
        return ()
    raw_tags = match.group(1)
    values = re.findall(r"`([^`]+)`", raw_tags)
    if not values:
        values = [part.strip() for part in raw_tags.split(",") if part.strip()]
    return tuple(dict.fromkeys(slug(value) for value in values if re.search(r"[A-Za-z0-9]", value)))


MAX_TITLE = 60


def shorten_title(title: str) -> str:
    title = re.sub(r"\s+", " ", title.replace("_", " ")).strip()
    if re.fullmatch(r"[a-z0-9.]+(?:-[a-z0-9.]+)+", title):
        title = title.replace("-", " ")
    title = re.sub(r"(?i)^fiche(?: simple| logiciel| complete| complète)?(?: - | )(?:vm )?", "", title)
    title = re.sub(r"(?i)\bvie systeme (?=\d)", "", title)
    title = title[:1].upper() + title[1:]
    if len(title) > MAX_TITLE:
        title = title[:MAX_TITLE].rsplit(" ", 1)[0].rstrip(" ,;:-–—") + "…"
    return title


def title_from(path: Path, text: str) -> str:
    for line in text.splitlines()[:60]:
        match = HEADING.match(line.strip())
        if match:
            title = match.group(1).replace("📄", "").strip()
            title = re.sub(r"(?i)\.md$", "", title)
            return shorten_title(title) or path.stem
    return shorten_title(path.stem)


def description_from(text: str) -> str:
    for line in text.splitlines()[:80]:
        candidate = line.strip()
        if not candidate or candidate.startswith(("#", "- **", "---", "```", ">", "|")):
            continue
        candidate = re.sub(r"[*_`]+", "", candidate)
        return candidate[:300]
    return ""


def rewrite_markdown_links(content: str, source: Path, routes: dict[Path, str]) -> tuple[str, int]:
    rewritten = 0
    in_code = False
    output_lines = []
    for line in content.splitlines():
        stripped = line.lstrip()
        if stripped.startswith(("```", "~~~")):
            in_code = not in_code
            output_lines.append(line)
            continue
        if in_code:
            output_lines.append(line)
            continue

        def replace_link(match: re.Match[str]) -> str:
            nonlocal rewritten
            target_text = match.group(2).strip()
            if target_text.startswith("<") and ">" in target_text:
                target = target_text[1 : target_text.index(">")]
                suffix = target_text[target_text.index(">") + 1 :]
                use_angle_brackets = True
            else:
                pieces = target_text.split(maxsplit=1)
                target = pieces[0]
                suffix = f" {pieces[1]}" if len(pieces) > 1 else ""
                use_angle_brackets = False

            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or target.startswith("/") or not parsed.path:
                return match.group(0)

            candidate = (source.parent / unquote(parsed.path)).resolve()
            variants = [candidate]
            if candidate.suffix.lower() == ".md":
                variants.append(candidate.with_suffix(""))
            else:
                variants.append(Path(f"{candidate}.md"))
            route = next((routes[item] for item in variants if item in routes), None)
            if route is None:
                return match.group(0)

            rewritten += 1
            destination = urlunsplit(("", "", f"/{route}", parsed.query, parsed.fragment))
            if use_angle_brackets:
                destination = f"<{destination}>"
            return f"[{match.group(1)}]({destination}{suffix})"

        output_lines.append(MARKDOWN_LINK.sub(replace_link, line))
    return "\n".join(output_lines), rewritten


def rewrite_internal_links(pages: list[Page]) -> tuple[list[Page], int]:
    routes = {
        (ROOT / page.source).resolve(): page.route
        for page in pages
        if not page.source.startswith("[")
    }
    result = []
    total_rewritten = 0
    for page in pages:
        if page.source.startswith("["):
            result.append(page)
            continue
        content, rewritten = rewrite_markdown_links(page.content, ROOT / page.source, routes)
        result.append(replace(page, content=content))
        total_rewritten += rewritten
    return result, total_rewritten


def source_pages() -> tuple[list[Page], list[str]]:
    pages: list[Page] = []
    skipped: list[str] = []
    for directory in SOURCE_DIRECTORIES:
        source_root = ROOT / directory
        if not source_root.is_dir():
            raise FileNotFoundError(f"Dossier source absent : {source_root}")

        for path in sorted(source_root.rglob("*")):
            if not path.is_file():
                continue
            relative = path.relative_to(source_root)
            if ".git" in relative.parts or any(part.startswith(".") for part in relative.parts):
                skipped.append(str(path.relative_to(ROOT)))
                continue
            if path.name.lower() in {"_sidebar.md", "_navbar.md"}:
                skipped.append(str(path.relative_to(ROOT)))
                continue

            try:
                text = path.read_text(encoding="utf-8")
            except (OSError, UnicodeError) as error:
                if not path.name.lower().endswith(".md"):
                    skipped.append(str(path.relative_to(ROOT)))
                    continue
                raise ValueError(f"Fichier illisible : {path.relative_to(ROOT)} ({error})") from error
            if not is_markdown(path, text):
                skipped.append(str(path.relative_to(ROOT)))
                continue
            front_matter = FRONT_MATTER.match(text)
            source_front_matter = front_matter.group(0) if front_matter else ""
            if front_matter:
                text = text[front_matter.end():]

            stem = path.name[:-3] if path.name.lower().endswith(".md") else path.name
            route_parts = [slug(directory)] + [slug(part) for part in relative.parts[:-1]] + [slug(stem)]
            route = "/".join(route_parts)
            pages.append(
                Page(
                    route=route,
                    title=title_from(path, text),
                    description=description_from(text),
                    tags=tags_from(text),
                    content=text.rstrip() + "\n",
                    source=str(path.relative_to(ROOT)),
                    timestamp=datetime.fromtimestamp(
                        path.stat().st_mtime, timezone.utc
                    ).isoformat(timespec="seconds").replace("+00:00", "Z"),
                    source_front_matter=source_front_matter,
                )
            )
    return disambiguate_titles(pages), skipped


def disambiguate_titles(pages: list[Page]) -> list[Page]:
    groups: dict[str, list[int]] = {}
    for index, page in enumerate(pages):
        groups.setdefault(page.title, []).append(index)

    def clean(part: str) -> str:
        text = re.sub(r"^\d+-", "", part).replace("-", " ")
        return text if len(text) <= 24 else text[:24].rsplit(" ", 1)[0]

    result = list(pages)
    for title, indexes in groups.items():
        if len(indexes) < 2:
            continue
        paths = [pages[i].route.split("/") for i in indexes]
        common = 0
        while all(len(p) > common + 1 for p in paths) and len({p[common] for p in paths}) == 1:
            common += 1
        for width in (1, 2):
            labels = [" / ".join(clean(part) for part in p[common:][:width]) for p in paths]
            if len(set(labels)) == len(labels):
                break
        else:
            labels = [f"{n}" for n in range(1, len(indexes) + 1)]
        for i, label in zip(indexes, labels):
            suffix = f" ({label})"
            result[i] = replace(pages[i], title=title[: max(MAX_TITLE - len(suffix), 10)].rstrip() + suffix)
    return result


def metadata(title: str, description: str, tags: tuple[str, ...], timestamp: str) -> str:
    return (
        "---\n"
        f"title: {json.dumps(title, ensure_ascii=False)}\n"
        f"description: {json.dumps(description, ensure_ascii=False)}\n"
        "published: true\n"
        f"date: {timestamp}\n"
        f"tags: {json.dumps(list(tags), ensure_ascii=False)}\n"
        "editor: markdown\n"
        f"dateCreated: {timestamp}\n"
        f"dateModified: {timestamp}\n"
        "---\n\n"
    )


def generated_pages(pages: list[Page]) -> list[Page]:
    timestamp = max(
        (page.timestamp for page in pages),
        default=datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
    )
    result = list(pages)
    category_links = []
    for directory, title in CATEGORY_TITLES.items():
        category_route = slug(directory)
        category_links.append(f"- [{title}](/{category_route}/00-index)")
        result.append(
            Page(
                route=f"{category_route}/00-index",
                title=title,
                description=f"Index des pages : {title}.",
                tags=("tssr", "index"),
                content=f"# {title}\n\nPages et sous-dossiers de cette rubrique.\n",
                source="[index genere]",
                timestamp=timestamp,
            )
        )

    result.append(
        Page(
            route="readme",
            title="Wiki TSSR AIS Cyber",
            description="Documentation technique TSSR, AIS et cyber.",
            tags=("tssr", "ais", "cyber"),
            content="# Wiki TSSR AIS Cyber\n\n" + "\n".join(category_links) + "\n",
            source="[accueil genere]",
            timestamp=timestamp,
        )
    )
    return disambiguate_titles(result)


def localize_pages(pages: list[Page], locale: str) -> list[Page]:
    internal_link = re.compile(r"\]\((<?)/(?!" + re.escape(locale) + r"/)")
    return [
        replace(
            page,
            route=f"{locale}/{'home' if page.route == 'readme' else page.route}",
            content=internal_link.sub(rf"](\1/{locale}/", page.content),
        )
        for page in pages
    ]


def glossary_acronyms() -> list[str]:
    path = Path(__file__).resolve().parent / "glossaire-wikijs.json"
    terms = json.loads(path.read_text(encoding="utf-8"))
    return sorted(
        {t["term"] for t in terms if re.fullmatch(r"[A-Z][A-Z0-9]{1,7}", t["term"])},
        key=len,
        reverse=True,
    )


PROTECTED = re.compile(r"`[^`]*`|!?\[[^\]]*\]\([^)]*\)|\[\[[^\]]*\]\]|https?://\S+|<[^>]+>")


def link_glossary_terms(pages: list[Page]) -> tuple[list[Page], int]:
    acronyms = glossary_acronyms()
    pattern = re.compile(r"(?<![\w/.\-])(" + "|".join(map(re.escape, acronyms)) + r")(?![\w\-])")
    result, total = [], 0
    for page in pages:
        if page.source.startswith("[") or page.source.startswith("06-documentation-ext/"):
            result.append(page)
            continue
        is_glossary = page.source.endswith("glossaire.md")
        seen: set[str] = set(re.findall(r"\[\[Glossary:([^\]]+)\]\]", page.content))
        in_code = False
        lines = []
        for line in page.content.split("\n"):
            if line.lstrip().startswith(("```", "~~~")):
                in_code = not in_code
            if in_code or line.lstrip().startswith("#"):
                lines.append(line)
                continue
            head, own = "", set()
            if is_glossary:
                entry = re.match(r"^(- \*\*([^*]+)\*\*[^:]*? : )(.+)$", line)
                if not entry:
                    lines.append(line)
                    continue
                head, line = entry.group(1), entry.group(3)
                own = {name.strip() for name in entry.group(2).split(" / ")}
            parts, last = [], 0
            for protected in PROTECTED.finditer(line):
                parts.append((line[last:protected.start()], True))
                parts.append((protected.group(0), False))
                last = protected.end()
            parts.append((line[last:], True))

            # link() runs immediately within this iteration, so the loop variables are safe
            # pylint: disable=cell-var-from-loop
            def link(match: re.Match[str]) -> str:
                nonlocal total
                term = match.group(1)
                if term in seen or term in own:
                    return term
                seen.add(term)
                total += 1
                return f"[[Glossary:{term}]]"

            lines.append(head + "".join(pattern.sub(link, text) if editable else text for text, editable in parts))
        result.append(replace(page, content="\n".join(lines)))
    return result, total


def validate_pages(pages: list[Page]) -> list[str]:
    errors: list[str] = []
    routes: dict[str, str] = {}
    for page in pages:
        if page.route in routes:
            errors.append(f"Route en doublon : {page.route} ({routes[page.route]} et {page.source})")
        else:
            routes[page.route] = page.source
        if not all(ROUTE_SEGMENT.fullmatch(part) for part in page.route.split("/")):
            errors.append(f"Route invalide : {page.route} ({page.source})")
        if not page.title.strip():
            errors.append(f"Titre absent : {page.source}")
    return errors


def output_path_for(output: Path, route: str) -> Path:
    return output.joinpath(*route.split("/")).with_suffix(".md")


def remove_stale_markdown(output: Path, pages: list[Page]) -> None:
    expected = {output_path_for(output, page.route) for page in pages}
    for path in output.rglob("*.md"):
        if path not in expected:
            path.unlink()


def write_tree(output: Path, pages: list[Page], refresh: bool) -> None:
    if output.exists() and any(output.iterdir()) and not refresh:
        raise FileExistsError(f"La sortie existe et n'est pas vide : {output}")
    output.mkdir(parents=True, exist_ok=True)
    if refresh:
        remove_stale_markdown(output, pages)
    for page in pages:
        destination = output_path_for(output, page.route)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(
            metadata(page.title, page.description, page.tags, page.timestamp) + page.content,
            encoding="utf-8",
            newline="\n",
        )


def write_manual_tree(output: Path, pages: list[Page], refresh: bool) -> None:
    if output.exists() and any(output.iterdir()) and not refresh:
        raise FileExistsError(f"La sortie existe et n'est pas vide : {output}")
    output.mkdir(parents=True, exist_ok=True)
    if refresh:
        remove_stale_markdown(output, pages)
    for page in pages:
        destination = output_path_for(output, page.route)
        destination.parent.mkdir(parents=True, exist_ok=True)
        content = TAG_LINE.sub("", page.content, count=1)
        content = re.sub(r"\n{3,}", "\n\n", content).lstrip()
        destination.write_text(content, encoding="utf-8", newline="\n")

    manifest_path = output / "IMPORT-MANIFEST.csv"
    with manifest_path.open("w", encoding="utf-8", newline="") as manifest_file:
        writer = csv.writer(manifest_file)
        writer.writerow(("route", "titre", "tags"))
        for page in pages:
            writer.writerow((f"/{page.route}", page.title, ", ".join(page.tags)))


def validate_tree(output: Path) -> int:
    files = sorted(output.rglob("*.md")) if output.is_dir() else []
    errors: list[str] = []
    seen_routes: set[str] = set()
    required = ("title:", "description:", "published: true", "date:", "tags:", "editor: markdown", "dateCreated:", "dateModified:")
    for path in files:
        route = "/".join(path.relative_to(output).with_suffix("").parts)
        if route in seen_routes:
            errors.append(f"Route en doublon : {route}")
        seen_routes.add(route)
        if not all(ROUTE_SEGMENT.fullmatch(part) for part in route.split("/")):
            errors.append(f"Route invalide : {route}")
        text = path.read_text(encoding="utf-8")
        match = FRONT_MATTER.match(text)
        if not match:
            errors.append(f"Front matter absent ou non ferme : {path.relative_to(output)}")
            continue
        front_matter = match.group(0)
        for key in required:
            if not re.search(rf"(?m)^{re.escape(key)}", front_matter):
                errors.append(f"Metadonnee absente ({key}) : {path.relative_to(output)}")

    if errors:
        print(f"ERREURS : {len(errors)}")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"OK : {len(files)} pages Markdown, routes uniques et front matter complet.")
    return 0


def validate_manual_tree(output: Path) -> int:
    files = sorted(output.rglob("*.md")) if output.is_dir() else []
    manifest = output / "IMPORT-MANIFEST.csv"
    errors: list[str] = []
    routes: set[str] = set()
    for path in files:
        route = "/".join(path.relative_to(output).with_suffix("").parts)
        if route in routes:
            errors.append(f"Route en doublon : {route}")
        routes.add(route)
        if not all(ROUTE_SEGMENT.fullmatch(part) for part in route.split("/")):
            errors.append(f"Route invalide : {route}")
        if FRONT_MATTER.match(path.read_text(encoding="utf-8")):
            errors.append(f"Front matter a retirer avant collage : {path.relative_to(output)}")

    if not manifest.is_file():
        errors.append("Manifeste absent : IMPORT-MANIFEST.csv")
    else:
        try:
            with manifest.open(encoding="utf-8", newline="") as manifest_file:
                rows = list(csv.DictReader(manifest_file))
            if len(rows) != len(files):
                errors.append(f"Manifeste : {len(rows)} lignes pour {len(files)} pages.")
            if any(not row.get("route") or not row.get("titre") for row in rows):
                errors.append("Manifeste : route ou titre absent.")
        except (OSError, UnicodeError, csv.Error) as error:
            errors.append(f"Manifeste illisible : {error}")

    if errors:
        print(f"ERREURS : {len(errors)}")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"OK : {len(files)} fichiers Markdown sans front matter et manifeste complet.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        help="dossier de sortie (defaut selon le mode choisi)",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="simuler la conversion sans ecrire")
    mode.add_argument("--check", action="store_true", help="valider un arbre d'import deja genere")
    parser.add_argument(
        "--manual",
        action="store_true",
        help="generer des pages Markdown sans front matter pour le copier-coller dans l'editeur",
    )
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="actualiser les pages generees dans un dossier de sortie existant",
    )
    parser.add_argument(
        "--glossary-in-sources",
        action="store_true",
        help="ecrire les liens [[Glossary:SIGLE]] directement dans les fichiers sources (idempotent)",
    )
    parser.add_argument(
        "--glossary-links",
        action="store_true",
        help="lier la premiere mention de chaque sigle du glossaire avec [[Glossary:SIGLE]]",
    )
    parser.add_argument(
        "--locale",
        help="prefixer routes et liens par une langue Wiki.js (ex. fr) ; l'accueil devient <langue>/home",
    )
    args = parser.parse_args()
    default_output = "export/wikijs-copier-coller" if args.manual else "export/wikijs-import-v2"
    output = (args.output or ROOT / default_output).resolve()

    if args.check:
        return validate_manual_tree(output) if args.manual else validate_tree(output)
    for directory in SOURCE_DIRECTORIES:
        source = (ROOT / directory).resolve()
        if output == source or source in output.parents:
            print("ERREUR : le dossier de sortie ne peut pas etre place dans une source.")
            return 1

    try:
        source, skipped = source_pages()
        if args.glossary_in_sources:
            linked, count = link_glossary_terms(source)
            if not args.dry_run:
                for before, after in zip(source, linked):
                    if before.content != after.content:
                        (ROOT / after.source).write_text(
                            after.source_front_matter + after.content, encoding="utf-8", newline="\n"
                        )
            source = linked
            print(f"Liens glossaire ecrits dans les sources : {count}")
        source, links_rewritten = rewrite_internal_links(source)
        pages = generated_pages(source)
        if args.locale:
            pages = localize_pages(pages, args.locale)
        if args.glossary_links:
            pages, glossary_links = link_glossary_terms(pages)
            print(f"Liens glossaire inseres : {glossary_links}")
    except (OSError, ValueError) as error:
        print(f"ERREUR : {error}")
        return 1

    errors = validate_pages(pages)
    if errors:
        print(f"ERREURS de routes : {len(errors)}")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Pages source : {len(source)}; index et accueil : {len(pages) - len(source)}")
    print(f"Fichiers ignores (dépôts Git, scripts, exports non Markdown) : {len(skipped)}")
    print(f"Liens locaux convertis vers Wiki.js : {links_rewritten}")
    if args.dry_run:
        mode_label = "copier-coller" if args.manual else "import avec front matter"
        print(f"Simulation OK ({mode_label}) : aucune modification ecrite.")
        return 0

    try:
        if args.manual:
            write_manual_tree(output, pages, args.refresh)
        else:
            write_tree(output, pages, args.refresh)
    except (OSError, FileExistsError) as error:
        print(f"ERREUR de sortie : {error}")
        return 1
    print(f"Arbre Wiki.js genere : {output}")
    return validate_manual_tree(output) if args.manual else validate_tree(output)


if __name__ == "__main__":
    sys.exit(main())