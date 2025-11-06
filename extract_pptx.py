#!/usr/bin/env python3
"""Extract text content from PowerPoint file and convert to markdown."""

from pptx import Presentation
import sys

def extract_pptx_to_markdown(pptx_path):
    """Extract content from PPTX and format as markdown."""
    prs = Presentation(pptx_path)
    markdown_content = []
    
    for slide_num, slide in enumerate(prs.slides, 1):
        slide_content = []
        
        # Extract text from all shapes in the slide
        for shape in slide.shapes:
            if hasattr(shape, "text") and shape.text.strip():
                text = shape.text.strip()
                slide_content.append(text)
        
        # Format the slide content
        if slide_content:
            # First line is typically the title
            if len(slide_content) > 0:
                title = slide_content[0]
                markdown_content.append(f"# {title}\n")
                
                # Add remaining content
                for item in slide_content[1:]:
                    # Check if it's a bullet point or regular text
                    lines = item.split('\n')
                    for line in lines:
                        line = line.strip()
                        if line:
                            # Add as bullet point if it looks like a list item
                            if not line.startswith('-') and not line.startswith('*'):
                                markdown_content.append(f"- {line}\n")
                            else:
                                markdown_content.append(f"{line}\n")
                
                markdown_content.append("\n====\n\n")
    
    return ''.join(markdown_content)

if __name__ == "__main__":
    pptx_file = "/vercel/sandbox/uploads/Comprehensive Analysis of ISA 510 & ISA 520.pptx"
    
    try:
        markdown = extract_pptx_to_markdown(pptx_file)
        print(markdown)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
