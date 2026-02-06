"""
Cybersecurity Course Expansion Pipeline
साइबरसिक्योरिटी कोर्स एक्सपेंशन पाइपलाइन
"""

from pipeline.paragraph_extractor import ParagraphExtractor, extractor
from pipeline.model_client import ModelClient, model_client
from pipeline.dataset_writer import DatasetWriter
from pipeline.orchestrator import PipelineOrchestrator, process_modules
from pipeline.utils import find_text_files, calculate_md5, format_size, create_directory, print_progress_bar
from pipeline.prompts import get_prompt_for_model, get_hinglish_examples

__version__ = "1.0.0"
__author__ = "Cybersecurity LLM Pipeline"
__description__ = "Pipeline for expanding cybersecurity course modules using multiple LLMs"

__all__ = [
    'ParagraphExtractor',
    'extractor',
    'ModelClient',
    'model_client',
    'DatasetWriter',
    'PipelineOrchestrator',
    'process_modules',
    'find_text_files',
    'calculate_md5',
    'format_size',
    'create_directory',
    'print_progress_bar',
    'get_prompt_for_model',
    'get_hinglish_examples'
]