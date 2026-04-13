import requests

def get_supported_languages():
    """Returns a list of supported code block languages."""
    return ['python', 'javascript', 'markdown', 'html', 'css']

def format_text_section(title, text):
    """Formats a text section into markdown."""
    safe_title = title.strip()
    if safe_title.startswith('#'):
        safe_title = f'\\#{safe_title}'
    # Check if text is a code block and escape backticks
    if text.strip().startswith('```') and text.strip().endswith('```'):
        escaped_text = text.replace('```', '````')
        return f"# {safe_title}\n\n{escaped_text}"
    return f"# {safe_title}\n\n{text}"

def format_code_block(language, content):
    """Formats a code block into markdown with optional language highlighting."""
    supported = get_supported_languages()
    # Escape backticks in content to prevent markdown interference
    escaped_content = content.replace('```', '````')
    if language not in supported:
        return f"```\n{escaped_content}\n```"
    return f"```{language}\n{escaped_content}\n```"

def render_document(document):
    """Renders a full document from a structured dictionary."""
    if not document:
        return ""
    
    sections = document.get('sections', [])
    rendered_parts = []
    
    for section in sections:
        section_type = section.get('type', 'text')
        title = section.get('title', '')
        content = section.get('content', '')
        
        if section_type == 'text':
            rendered_parts.append(format_text_section(title, content))
        elif section_type == 'code':
            rendered_parts.append(format_code_block(title, content))
    
    return "\n\n".join(rendered_parts)