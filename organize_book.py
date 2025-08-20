#!/usr/bin/env python3
"""
Android Development Book Organizer
Generates EPUB, PDF, and HTML with proper structure + reliable syntax highlighting.
- HTML: Pygments via codehilite (CSS classes + stylesheet)
- EPUB: Pygments via codehilite (inline styles, no external CSS required)
- PDF:  Pandoc --highlight-style=tango
"""

import os
import re
import yaml
import markdown
from datetime import datetime
from ebooklib import epub
from pathlib import Path

# ---- Pygments availability check (just to surface problems early)
try:
    import pygments  # noqa: F401
    from pygments.formatters import HtmlFormatter
    PYGMENTS_OK = True
except Exception as _e:
    print("WARNING: Pygments not available – HTML/EPUB highlighting will not work.")
    PYGMENTS_OK = False
    HtmlFormatter = None  # type: ignore

# ---------- Helpers ----------
_slug_re = re.compile(r'[^a-z0-9]+')
def slugify(text: str) -> str:
    s = text.strip().lower()
    s = _slug_re.sub('-', s)
    return s.strip('-')

def extract_h1_title(file_path):
    """Extract H1 title from markdown file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        h1_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
        if h1_match:
            return h1_match.group(1).strip()
        return Path(file_path).stem.replace('_', ' ').title()
    except Exception as e:
        print(f"Error extracting title from {file_path}: {e}")
        return Path(file_path).stem.replace('_', ' ').title()

def load_book_structure(config_path):
    """Load book structure from YAML config"""
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def load_cover_template(cover_path, date_str):
    """Load and format cover template"""
    with open(cover_path, 'r', encoding='utf-8') as f:
        cover_content = f.read()
    return cover_content.replace('{{ date }}', date_str)

def pygments_css(scope='.codehilite', style='tango'):
    if not PYGMENTS_OK:
        return ''
    return HtmlFormatter(style=style).get_style_defs(scope)

# ---------- Markdown conversion wrappers ----------
def md_to_html_with_classes(md_text: str, style: str = 'tango') -> str:
    """
    HTML route for the standalone HTML book:
    - Uses codehilite with CSS classes (lighter markup)
    - You MUST include the stylesheet we generate via pygments_css()
    """
    extensions = ['fenced_code', 'codehilite']
    extension_configs = {
        'codehilite': {
            'use_pygments': True,
            'guess_lang': False,
            'noclasses': False,  # <--- classes, not inline
            'pygments_style': style,
            'linenums': False,
        }
    }
    return markdown.markdown(md_text, extensions=extensions, extension_configs=extension_configs)

def md_to_html_inline_styles(md_text: str, style: str = 'tango') -> str:
    """
    EPUB route:
    - Uses codehilite with inline styles so EPUB readers cannot strip CSS.
    - This avoids the common "no highlighting in EPUB" issue.
    """
    extensions = ['fenced_code', 'codehilite']
    extension_configs = {
        'codehilite': {
            'use_pygments': True,
            'guess_lang': False,
            'noclasses': True,   # <--- inline styles
            'pygments_style': style,
            'linenums': False,
        }
    }
    return markdown.markdown(md_text, extensions=extensions, extension_configs=extension_configs)

# ---------- EPUB ----------
def create_epub_book(chapters_dir, output_path, structure, cover_html):
    """Create EPUB book from organized chapters with inline styled highlighting."""
    book = epub.EpubBook()

    # Metadata
    book.set_identifier('android_development_kotlin_guide')
    book.set_title('Complete Android Development with Kotlin')
    book.set_language('en')
    book.add_author('Android Development Experts')

    # Cover page
    cover = epub.EpubHtml(title='Cover', file_name='cover.xhtml', lang='en')
    cover.content = cover_html
    book.add_item(cover)

    toc = []
    spine = ['nav', cover]

    for section_name, chapter_files in structure['sections'].items():
        section_slug = slugify(section_name)

        # Section page
        section_html = f'''
        <html>
          <head>
            <title>{section_name}</title>
            <meta charset="utf-8"/>
            <style>
              body {{ text-align: center; font-family: sans-serif; }}
              h1 {{ font-size: 2em; margin-top: 2em; }}
            </style>
          </head>
          <body>
            <h1>{section_name}</h1>
          </body>
        </html>
        '''
        section_page = epub.EpubHtml(
            title=section_name,
            file_name=f'section_{section_slug}.xhtml',
            lang='en'
        )
        section_page.content = section_html
        book.add_item(section_page)
        spine.append(section_page)
        toc.append(epub.Link(section_page.file_name, section_name, section_slug))

        # Chapters
        section_chapters = []
        for chapter_file in chapter_files:
            chapter_path = os.path.join(chapters_dir, chapter_file)
            if not os.path.exists(chapter_path):
                print(f"Warning: Chapter file not found: {chapter_file}")
                continue

            with open(chapter_path, 'r', encoding='utf-8') as f:
                content = f.read()

            title = extract_h1_title(chapter_path)
            title_slug = slugify(title)

            # Convert MD -> HTML with INLINE styles for reliability in EPUBs
            html_body = md_to_html_inline_styles(content, style='tango')

            chapter_content = f'''
            <html>
              <head>
                <title>{title}</title>
                <meta charset="utf-8"/>
                <style>
                  body {{ font-family: sans-serif; line-height: 1.6; margin: 2em; }}
                  h1 {{ border-bottom: 1px solid #ddd; padding-bottom: 0.3em; }}
                  code {{ background: #f5f5f5; padding: 0.2em 0.4em; border-radius: 3px; }}
                  pre {{ background: #f5f5f5; padding: 1em; overflow: auto; }}
                </style>
              </head>
              <body>
                <h1 id="{title_slug}">{title}</h1>
                {html_body}
              </body>
            </html>
            '''

            chapter = epub.EpubHtml(
                title=title,
                file_name=f'chapter_{chapter_file.replace(".md", ".xhtml")}',
                lang='en'
            )
            chapter.content = chapter_content
            book.add_item(chapter)
            spine.append(chapter)
            section_chapters.append(epub.Link(chapter.file_name, title, title_slug))

        toc.append((epub.Section(section_name), section_chapters))

    # Navigation
    book.toc = toc
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())

    # Spine
    book.spine = spine

    # Write file
    epub.write_epub(str(output_path), book, {})
    print(f"EPUB created successfully: {output_path}")

# ---------- PDF (Pandoc) ----------
def create_pdf_book(chapters_dir, output_path, structure):
    """Create PDF via Pandoc (XeLaTeX) with highlighting."""
    combined_md = "# Complete Android Development with Kotlin\n\n"
    combined_md += f"*Generated on {datetime.now().strftime('%B %d, %Y')}*\n\n"

    for section_name, chapter_files in structure['sections'].items():
        combined_md += f"\n# {section_name}\n\n"
        for chapter_file in chapter_files:
            chapter_path = os.path.join(chapters_dir, chapter_file)
            if not os.path.exists(chapter_path):
                print(f"Warning: Chapter file not found: {chapter_file}")
                continue
            with open(chapter_path, 'r', encoding='utf-8') as f:
                content = f.read()
            title = extract_h1_title(chapter_path)
            combined_md += f"\n## {title}\n\n"
            combined_md += content + "\n\n"

    temp_md = "combined_book.md"
    with open(temp_md, 'w', encoding='utf-8') as f:
        f.write(combined_md)

    cmd = (
        f"pandoc {temp_md} -o {output_path} "
        f"--pdf-engine=xelatex "
        f"--highlight-style=tango "
        f"-V geometry:margin=1in -V fontsize=12pt"
    )
    rc = os.system(cmd)
    if rc != 0:
        print("Pandoc returned non-zero exit code; check your LaTeX toolchain.")
    os.remove(temp_md)
    print(f"PDF created successfully: {output_path}")

# ---------- Single-file HTML ----------
def create_html_book(chapters_dir, output_path, structure):
    """Create single-file HTML with Pygments (CSS classes + stylesheet)."""
    css = pygments_css(style='tango') if PYGMENTS_OK else ''

    html_content = f'''
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      <title>Complete Android Development with Kotlin</title>
      <style>
        body {{ font-family: sans-serif; line-height: 1.6; max-width: 800px; margin: 0 auto; padding: 20px; }}
        h1 {{ border-bottom: 2px solid #ddd; padding-bottom: 0.3em; }}
        h2 {{ border-bottom: 1px solid #eee; padding-bottom: 0.3em; margin-top: 1.5em; }}
        code {{ background: #f5f5f5; padding: 0.2em 0.4em; border-radius: 3px; }}
        pre {{ background: #f5f5f5; padding: 1em; overflow: auto; }}
        .toc {{ background: #f9f9f9; padding: 15px; border-radius: 5px; }}
        .toc ul {{ padding-left: 20px; }}
        .section {{ margin-top: 2em; }}
        /* Pygments classes */
        {css}
      </style>
    </head>
    <body>
      <h1>Complete Android Development with Kotlin</h1>
      <p><em>A Comprehensive Guide to Modern Android App Development</em></p>
      <p>Generated on {datetime.now().strftime("%B %d, %Y")}</p>

      <div class="toc">
        <h2>Table of Contents</h2>
        <ul>
    '''

    # TOC
    for section_name, chapter_files in structure['sections'].items():
        section_id = slugify(section_name)
        html_content += f'<li><a href="#{section_id}">{section_name}</a><ul>'
        for chapter_file in chapter_files:
            chapter_path = os.path.join(chapters_dir, chapter_file)
            if os.path.exists(chapter_path):
                title = extract_h1_title(chapter_path)
                html_content += f'<li><a href="#{slugify(title)}">{title}</a></li>'
        html_content += '</ul></li>'

    html_content += '''
        </ul>
      </div>
    '''

    # Sections + chapters
    for section_name, chapter_files in structure['sections'].items():
        section_id = slugify(section_name)
        html_content += f'<div class="section">\n<h2 id="{section_id}">{section_name}</h2>\n'
        for chapter_file in chapter_files:
            chapter_path = os.path.join(chapters_dir, chapter_file)
            if not os.path.exists(chapter_path):
                print(f"Warning: Chapter file not found: {chapter_file}")
                continue
            with open(chapter_path, 'r', encoding='utf-8') as f:
                content = f.read()

            title = extract_h1_title(chapter_path)
            chapter_html = md_to_html_with_classes(content, style='tango')

            html_content += f'<h3 id="{slugify(title)}">{title}</h3>\n'
            html_content += chapter_html + '\n'
        html_content += '</div>\n'

    html_content += '''
    </body>
    </html>
    '''

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html_content)

    print(f"HTML created successfully: {output_path}")

# ---------- Main ----------
def main():
    base_dir = Path(__file__).parent
    chapters_dir = base_dir / "chapters"
    config_dir = base_dir / "config"
    output_dir = base_dir / "dist"
    output_dir.mkdir(exist_ok=True)

    structure = load_book_structure(config_dir / "book-structure.yaml")

    date_str = datetime.now().strftime("%B %d, %Y")
    cover_html = load_cover_template(config_dir / "cover.xml", date_str)

    # Debug info
    print(f"Pygments available: {PYGMENTS_OK}")

    create_epub_book(chapters_dir, output_dir / "Android_Development_With_Kotlin.epub", structure, cover_html)
    create_pdf_book(chapters_dir, output_dir / "Android_Development_With_Kotlin.pdf", structure)
    create_html_book(chapters_dir, output_dir / "Android_Development_With_Kotlin.html", structure)

    print("All book formats created successfully!")

if __name__ == "__main__":
    main()