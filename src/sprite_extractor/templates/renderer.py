from pathlib import Path

from jinja2 import Environment, PackageLoader, StrictUndefined


environment = Environment(
    loader=PackageLoader("sprite_extractor", "templates"),
    trim_blocks=True,
    lstrip_blocks=True,
    keep_trailing_newline=True,
    undefined=StrictUndefined,
    autoescape=False,
)


def render_template(
    template_name: str,
    output_path: Path,
    **context: object,
) -> Path:
    """Render a template and write it to a file."""
    template = environment.get_template(template_name)

    content = template.render(**context)

    output_path.write_text(content, encoding="utf-8")

    return output_path
