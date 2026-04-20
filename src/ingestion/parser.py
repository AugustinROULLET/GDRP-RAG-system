import re
from typing import List
from src.core.models import Chunk

class GDPRParser:
    """Parse le texte du GDPR en chunks structurés"""
    
    def __init__(self):
        self.current_context = {
            "chapter": 0,
            "chapter_title": "",
            "section": 0,
            "section_title": "",
            "article": 0,
            "article_title": ""
        }
    
    def parse(self, text: str) -> List[Chunk]:
        chunks = []
        looking_for = None
        
        for line in text.split("\n"):
            line = line.strip()
            
            if not line:
                continue
            
            # Detect new chapter
            if re.match(r'CHAPTER\s+[IVXLCO]+', line):
                match = re.search(r'CHAPTER\s+([IVXLCO]+)', line)
                if match:
                    self._update_chapter(match.group(1))
                looking_for = "chapter"
                continue
            
            # Detect new Section
            if re.match(r'Section\s+\d+', line):
                match = re.search(r'Section\s+(\d+)', line)
                if match:
                    self._update_section(match.group(1))
                looking_for = "section"
                continue

            # Detect new article
            if re.match(r'Article\s+\d+', line):
                match = re.search(r'Article\s+(\d+)', line)
                if match:
                    self._update_article(match.group(1))
                looking_for = "article"
                continue
            
            # capture titles (if we are looking for titles)
            if looking_for and line and not re.match(r'^\d+\.', line):
                self._set_title(looking_for, line)
                looking_for = None
                continue
            
            # capture paragraphs
            match = re.match(r'^(\d+)\.\s+(.*)', line)
            if match:
                chunks.append(self._create_chunk(match.group(1), match.group(2)))
                continue
            
            # Ajout au texte du dernier chunk
            if chunks and line:
                chunks[-1].text += " " + line
        
        return chunks
    
    def _update_chapter(self, chapter_num: str):
        self.current_context["chapter"] = self._roman_to_int(chapter_num)
        self.current_context["section"] = 0
    
    def _update_section(self, section_num: str):
        self.current_context["section"] = int(section_num)
    
    def _update_article(self, article_num: str):
        self.current_context["article"] = int(article_num)
    
    def _set_title(self, title_type: str, title: str):
        key = f"{title_type}_title"
        self.current_context[key] = title
    
    def _create_chunk(self, paragraph_num: str, text: str) -> Chunk:
        return Chunk(
            article=self.current_context["article"],
            paragraph=int(paragraph_num),
            text=text,
            article_title=self.current_context["article_title"],
            chapter=self.current_context["chapter"],
            chapter_title=self.current_context["chapter_title"],
            section=self.current_context["section"],
            section_title=self.current_context["section_title"]
        )
    
    @staticmethod
    def _roman_to_int(roman: str) -> int:
        values = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100}
        result = 0
        for i, c in enumerate(roman):
            if i + 1 < len(roman) and values.get(roman[i+1], 0) > values.get(c, 0):
                result -= values.get(c, 0)
            else:
                result += values.get(c, 0)
        return result