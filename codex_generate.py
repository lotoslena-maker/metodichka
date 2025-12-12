from pathlib import Path

from docxtpl import DocxTemplate

try:
    import json5 as json_loader
except ImportError:  # pragma: no cover
    import json as json_loader


def slugify_topic(name: str) -> str:
    """Make a filesystem-friendly chunk from the topic text."""
    cleaned = "".join(ch if ch.isalnum() or ch in " _.-" else "_" for ch in name)
    cleaned = cleaned.strip().replace(" ", "_")
    cleaned = cleaned.strip("._-")
    return cleaned or "Без_теми"


def main() -> None:
    base_dir = Path(__file__).parent
    template_path = base_dir / "template" / "MP_template_TPP.docx"
    json_path = base_dir / "json" / "lesson.json"
    output_dir = base_dir / "outputs"

    if not template_path.exists():
        raise FileNotFoundError(f"Template not found: {template_path}")

    if not json_path.exists():
        raise FileNotFoundError(f"Context file not found: {json_path}")

    with open(json_path, "r", encoding="utf-8") as f:
        context = json_loader.load(f)

    doc = DocxTemplate(template_path)
    doc.render(context)

    topic_name = context.get("topic", "Без_теми")
    output_filename = f"Lesson_{slugify_topic(topic_name)}.docx"

    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / output_filename
    doc.save(output_path)

    print(f"Готовий документ створено: {output_path}")


if __name__ == "__main__":
    main()
