import multiprocessing
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from typing import List, Callable, Any
import re

class ParallelTextProcessor:
    def __init__(self, max_workers: int = None):
        self.max_workers = max_workers or multiprocessing.cpu_count()
    
    def chunk_text(self, text: str, chunk_size: int = 1000) -> List[str]:
        """Break text into chunks for parallel processing"""
        words = text.split()
        chunks = []
        for i in range(0, len(words), chunk_size):
            chunks.append(' '.join(words[i:i + chunk_size]))
        return chunks
    
    def process_chunks_parallel(self, chunks: List[str], processor_func: Callable) -> List[Any]:
        """Process text chunks in parallel using ProcessPoolExecutor"""
        with ProcessPoolExecutor(max_workers=self.max_workers) as executor:
            results = list(executor.map(processor_func, chunks))
        return results
    
    def process_chunks_threaded(self, chunks: List[str], processor_func: Callable) -> List[Any]:
        """Process text chunks using threads for I/O-bound tasks"""
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            results = list(executor.map(processor_func, chunks))
        return results

def count_words_in_chunk(text: str) -> int:
    """Helper function for parallel word counting"""
    return len(text.split())
