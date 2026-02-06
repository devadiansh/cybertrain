"""
Paragraph Extractor Module
Extracts paragraphs from text files for processing
Text files se paragraphs extract karne ka module
"""

import os
from typing import List, Tuple

class ParagraphExtractor:
    """
    Extracts paragraphs from text files
    Text files se paragraphs extract karta hai
    """
    
    def __init__(self):
        """Initialize paragraph extractor"""
        pass
    
    def extract_from_file(self, file_path: str) -> List[Tuple[str, str, int]]:
        """
        Extract paragraphs from a text file
        Text file se paragraphs extract karein
        
        Args:
            file_path: Path to text file - Text file ka path
            
        Returns:
            List of tuples (module_name, paragraph_text, paragraph_id)
            Tuple ki list (module_name, paragraph_text, paragraph_id)
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Get module name from filename
            module_name = os.path.splitext(os.path.basename(file_path))[0]
            
            # Split into paragraphs (by double newline)
            raw_paragraphs = content.split('\n\n')
            
            paragraphs = []
            for idx, para in enumerate(raw_paragraphs, 1):
                para = para.strip()
                # Filter out empty or very short paragraphs
                if para and len(para) > 10:
                    paragraphs.append((module_name, para, idx))
            
            # If no paragraphs found with double newline, split by single newline
            if len(paragraphs) < 2:
                paragraphs = []
                raw_lines = content.split('\n')
                current_para = []
                
                for line in raw_lines:
                    line = line.strip()
                    if line:
                        current_para.append(line)
                    elif current_para:
                        # Join accumulated lines into a paragraph
                        para_text = ' '.join(current_para)
                        if para_text and len(para_text) > 10:
                            paragraphs.append((module_name, para_text, len(paragraphs) + 1))
                        current_para = []
                
                # Add last paragraph if exists
                if current_para:
                    para_text = ' '.join(current_para)
                    if para_text and len(para_text) > 10:
                        paragraphs.append((module_name, para_text, len(paragraphs) + 1))
            
            print(f"Extracted {len(paragraphs)} paragraphs from {module_name}")
            print(f"{module_name} se {len(paragraphs)} paragraphs extract kiye")
            
            return paragraphs
            
        except Exception as e:
            print(f"Error extracting from {file_path}: {e}")
            print(f"{file_path} se extract karne mein error: {e}")
            return []

# Global instance for convenience
extractor = ParagraphExtractor()