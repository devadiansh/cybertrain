"""
Main orchestrator for the LLM pipeline
Processes multiple files through multiple models
LLM pipeline ka main orchestrator
Multiple files ko multiple models se process karta hai
"""

import os
import sys
from datetime import datetime

from pipeline.paragraph_extractor import ParagraphExtractor
from pipeline.model_client import ModelClient
from pipeline.dataset_writer import DatasetWriter
from pipeline.utils import find_text_files, print_progress_bar

class PipelineOrchestrator:
    """
    Orchestrates the complete processing pipeline
    Complete processing pipeline ko orchestrate karta hai
    """
    
    def __init__(self):
        """
        Initialize orchestrator with all components
        Sabhi components ke saath orchestrator initialize karein
        """
        self.extractor = ParagraphExtractor()
        self.model_client = ModelClient()
        self.dataset_writer = None
        
        # Statistics - Statistics
        self.stats = {
            "files_processed": 0,
            "paragraphs_processed": 0,
            "models_called": 0,
            "start_time": None,
            "end_time": None
        }
    
    def process_folder(self, input_folder: str, output_file: str = "pretrain.jsonl") -> bool:
        """
        Process all text files in a folder
        Folder mein sabhi text files ko process karein
        
        Args:
            input_folder: Folder containing text files
                          Text files wala folder
            output_file: Output JSONL filename
                         Output JSONL filename
                         
        Returns:
            True if successful, False otherwise
            Successful hone par True, nahi to False
        """
        print(f"🚀 Starting pipeline processing...")
        print(f"🚀 Pipeline processing shuru kar rahe hain...")
        print(f"📁 Input folder: {input_folder}")
        print(f"📁 Input folder: {input_folder}")
        print(f"💾 Output file: {output_file}")
        print(f"💾 Output file: {output_file}")
        
        self.stats["start_time"] = datetime.now()
        
        try:
            # Initialize dataset writer - Dataset writer initialize karein
            self.dataset_writer = DatasetWriter(output_file)
            
            # Find all text files - Sabhi text files dhoondhein
            text_files = find_text_files(input_folder)
            
            if not text_files:
                print("❌ No text files found in the input folder")
                print("❌ Input folder mein koi text files nahi mili")
                return False
            
            print(f"📊 Processing {len(text_files)} files...")
            print(f"📊 {len(text_files)} files process kar rahe hain...")
            
            # Process each file - Har file process karein
            for file_idx, file_path in enumerate(text_files, 1):
                self._process_single_file(file_path, file_idx, len(text_files))
            
            # Complete processing - Processing complete karein
            self.stats["end_time"] = datetime.now()
            
            self._print_summary()
            
            return True
            
        except Exception as e:
            print(f"❌ Error in pipeline processing: {e}")
            print(f"❌ Pipeline processing mein error: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def _process_single_file(self, file_path: str, file_idx: int, total_files: int):
        """
        Process a single text file through all models
        Ek text file ko sabhi models se process karein
        
        Args:
            file_path: Path to the text file - Text file ka path
            file_idx: File index for progress - Progress ke liye file index
            total_files: Total number of files - Files ki total sankhya
        """
        print(f"\n📄 Processing file {file_idx}/{total_files}: {os.path.basename(file_path)}")
        print(f"📄 File {file_idx}/{total_files} process kar rahe hain: {os.path.basename(file_path)}")
        
        # Extract paragraphs from file - File se paragraphs extract karein
        paragraphs = self.extractor.extract_from_file(file_path)
        
        if not paragraphs:
            print(f"⚠️  No paragraphs extracted from {file_path}")
            print(f"⚠️  {file_path} se koi paragraphs extract nahi hue")
            return
        
        print(f"📝 Found {len(paragraphs)} paragraphs to process")
        print(f"📝 Process karne ke liye {len(paragraphs)} paragraphs mile")
        
        # Get all available models - Sabhi available models prapt karein
        all_models = self.model_client.get_all_models()
        
        # Calculate total processing units - Total processing units calculate karein
        total_units = len(paragraphs) * len(all_models)
        current_unit = 0
        
        # Process each paragraph through each model - Har paragraph ko har model se process karein
        for module_name, paragraph_text, paragraph_id in paragraphs:
            for model_name in all_models:
                current_unit += 1
                
                # Update progress bar - Progress bar update karein
                prefix = f"File {file_idx}/{total_files}"
                print_progress_bar(current_unit, total_units, prefix)
                
                # Get model tone - Model tone prapt karein
                tone = self.model_client.get_model_tone(model_name)
                
                # Process through model - Model se process karein
                try:
                    result = self.model_client.process_paragraph(model_name, paragraph_text)
                    
                    # Create record - Record banaye
                    record = self.dataset_writer.create_record(
                        module_name=module_name,
                        paragraph_id=paragraph_id,
                        model_name=model_name,
                        tone=tone,
                        english_text=result["english"],
                        hinglish_text=result["hinglish"]
                    )
                    
                    # Write record - Record likhe
                    self.dataset_writer.write_record(record)
                    
                    # Update statistics - Statistics update karein
                    self.stats["paragraphs_processed"] += 1
                    self.stats["models_called"] += 1
                    
                except Exception as e:
                    print(f"\n⚠️  Error processing paragraph {paragraph_id} with {model_name}: {e}")
                    print(f"⚠️  Paragraph {paragraph_id} ko {model_name} se process karne mein error: {e}")
        
        # Update file statistics - File statistics update karein
        self.stats["files_processed"] += 1
    
    def _print_summary(self):
        """
        Print processing summary
        Processing summary print karein
        """
        duration = self.stats["end_time"] - self.stats["start_time"]
        
        print("\n" + "="*60)
        print("📊 PROCESSING SUMMARY")
        print("📊 PROCESSING SUMMARY")
        print("="*60)
        print(f"✅ Files processed: {self.stats['files_processed']}")
        print(f"✅ Process ki gai files: {self.stats['files_processed']}")
        print(f"✅ Paragraphs processed: {self.stats['paragraphs_processed']}")
        print(f"✅ Process kiye gaye paragraphs: {self.stats['paragraphs_processed']}")
        print(f"✅ Model calls made: {self.stats['models_called']}")
        print(f"✅ Kiye gaye model calls: {self.stats['models_called']}")
        
        if self.dataset_writer:
            writer_stats = self.dataset_writer.get_stats()
            print(f"✅ Records written: {writer_stats['records_written']}")
            print(f"✅ Likhe gaye records: {writer_stats['records_written']}")
            print(f"✅ Output file: {writer_stats['output_file']}")
            print(f"✅ Output file: {writer_stats['output_file']}")
        
        # Check if Ollama was used - Ollama use hua tha ya nahi check karein
        if hasattr(self.model_client, 'ollama_available'):
            if self.model_client.ollama_available:
                print(f"🤖 LLM Models: llama3, mistral, phi3 (Ollama)")
            else:
                print(f"⚠️  LLM Models: Stub Mode (Ollama not running)")
        
        print(f"⏱️  Total time: {duration}")
        print(f"⏱️  Total time: {duration}")
        print("="*60)
        print("🎉 Processing complete! Ready for next steps.")
        print("🎉 Processing complete! Agle steps ke liye ready.")

# Global function for easy access - Easy access ke liye global function
def process_modules(input_folder: str, output_file: str = "pretrain.jsonl") -> bool:
    """
    Process all modules in a folder
    Folder mein sabhi modules ko process karein
    
    Args:
        input_folder: Folder containing text files
                      Text files wala folder
        output_file: Output JSONL filename
                     Output JSONL filename
                     
    Returns:
        True if successful, False otherwise
        Successful hone par True, nahi to False
    """
    orchestrator = PipelineOrchestrator()
    return orchestrator.process_folder(input_folder, output_file)