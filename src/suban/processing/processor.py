
import spacy

from spacy.tokens import Token
from typing import Iterable, Counter

from .cleaning import clean_srt

class ProcessedFile:
    pass

class Processor:
    def __init__(self):
        self.nlp = spacy.load("es_dep_news_trf", disable=["parser", "ner"])

    def _valid_token(self, token: Token) -> bool:
        CONTENT_POS = {"NOUN", "VERB", "ADJ", "ADV", "AUX"}
        return token.is_alpha and token.pos_ in CONTENT_POS

    def process_srt(self, handle: Iterable[str]) -> ProcessedFile:
        word_count: dict[str, int] = {}

        for doc in self.nlp.pipe(clean_srt(handle)):
            for tok in doc:
                """
                prefix = 'valid' if self._valid_token(tok) else 'INVALID'
                
                print(" ".join([
                    f'{prefix:>6}',
                    f'{str(tok):>12}',
                    f'{tok.lemma_:>12}', 
                    f'{tok.pos_:>6}',
                    f'{tok.is_alpha:>6}',
                    f'{tok.is_stop:>6}',
                ]))
                """

                if not self._valid_token(tok):
                    continue

                if tok.lemma_ not in word_count:
                    word_count[tok.lemma_] = 1
                else:
                    word_count[tok.lemma_] += 1

        from pprint import pprint
        pprint(word_count)