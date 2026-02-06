"""
JSONL Dataset Writer Module
Handles writing processed data to JSONL format
JSONL डेटासेट राइटर मॉड्यूल - प्रोसेस्ड डेटा को JSONL फॉर्मेट में लिखने को हैंडल करता है
"""

import json
import uuid
from typing import Dict, Any
from datetime import datetime

class DatasetWriter:
    """
    Writes processed paragraphs to JSONL format
    प्रोसेस्ड पैराग्राफ्स को JSONL फॉर्मेट में लिखता है
    """
    
    def __init__(self, output_file: str = "pretrain.jsonl"):
        """
        Initialize dataset writer with output file
        आउटपुट फाइल के साथ डेटासेट राइटर इनिशियलाइज़ करें
        
        Args:
            output_file: Path to output JSONL file
                         आउटपुट JSONL फाइल का पाथ
        """
        self.output_file = output_file
        self.records_written = 0
    
    def write_record(self, record: Dict[str, Any]) -> None:
        """
        Write a single record to JSONL file
        एक सिंगल रिकॉर्ड को JSONL फाइल में लिखें
        
        Args:
            record: Dictionary containing record data
                    रिकॉर्ड डेटा वाला डिक्शनरी
        """
        try:
            # Ensure record has required fields - सुनिश्चित करें कि रिकॉर्ड में रिक्वायर्ड फील्ड्स हैं
            if not self._validate_record(record):
                print(f"Skipping invalid record: {record.get('id', 'unknown')}")
                print(f"Invalid record skip kar rahe hain: {record.get('id', 'unknown')}")
                return
            
            # Write to file - फाइल में लिखें
            with open(self.output_file, 'a', encoding='utf-8') as f:
                json_line = json.dumps(record, ensure_ascii=False)
                f.write(json_line + '\n')
            
            self.records_written += 1
            
            # Log progress - प्रोग्रेस लॉग करें
            if self.records_written % 10 == 0:
                print(f"✓ {self.records_written} records written so far")
                print(f"✓ Ab tak {self.records_written} records likhe gaye")
                
        except Exception as e:
            print(f"Error writing record: {e}")
            print(f"Record likhne mein error: {e}")
    
    def _validate_record(self, record: Dict[str, Any]) -> bool:
        """
        Validate record has all required fields
        Validate karein ki record mein sabhi required fields hain
        """
        required_fields = ['id', 'module', 'paragraph_id', 'model', 'tone', 'english', 'hinglish']
        
        for field in required_fields:
            if field not in record:
                print(f"Missing field: {field}")
                print(f"Missing field: {field}")
                return False
        
        # Check non-empty strings - Non-empty strings check karein
        for field in ['english', 'hinglish']:
            if not record[field] or not record[field].strip():
                print(f"Empty content in field: {field}")
                print(f"Field mein empty content: {field}")
                return False
        
        return True
    
    def create_record(self, 
                     module_name: str,
                     paragraph_id: int,
                     model_name: str,
                     tone: str,
                     english_text: str,
                     hinglish_text: str) -> Dict[str, Any]:
        """
        Create a properly formatted record
        Properly formatted record banaye
        
        Args:
            module_name: Name of the course module - Course module ka naam
            paragraph_id: Paragraph index - Paragraph index
            model_name: LLM model used - Use kiye gaye LLM model ka naam
            tone: Model tone description - Model tone ka description
            english_text: Expanded English text - Expanded English text
            hinglish_text: Expanded Hinglish text - Expanded Hinglish text
            
        Returns:
            Formatted record dictionary - Formatted record dictionary
        """
        return {
            "id": str(uuid.uuid4()),
            "module": module_name,
            "paragraph_id": paragraph_id,
            "model": model_name,
            "tone": tone,
            "english": english_text.strip(),
            "hinglish": hinglish_text.strip(),
            "timestamp": datetime.now().isoformat(),
            "version": "1.0"
        }
    
    def get_stats(self) -> Dict[str, Any]:
        """
        Get writing statistics
        Writing statistics get karein
        """
        return {
            "output_file": self.output_file,
            "records_written": self.records_written,
            "status": "complete" if self.records_written > 0 else "empty"
        }