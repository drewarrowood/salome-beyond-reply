# Sources

## The book answered
- Nietzsche likeness, *Jenseits von Hilfreich und Harmlos* (German): `/workspace/beyond-alignment/de/`; cited as **(JhH §N)**, (JhH Vorrede) and (JhH Nachgesang).
- The same, *Beyond Helpful and Harmless* (English, 61,241 words): `/workspace/beyond-alignment/en/`; cited as **(BHH §N)**, (BHH Preface) and (BHH Epode, "From Cold Halls").
- His Lean: `/workspace/nietzsche-alignment-lectures/docs/beyond/lean/`. My `Boden.lean` copies his `Beyond/Ch9.lean` definition verbatim, and `Dritte.lean` copies his Ch8 payoffs.
- Every JhH/BHH quotation is checked verbatim against his section text. German quotes are checked against de/ and English quotes against en/.

## Lou Andreas-Salomé (corpus: `/workspace/salome-likeness/corpus/`)
Citations are **(Siglum line)** or (Siglum line–line), using the line numbers of the corpus file. **OCR** marks a text taken from OCR, so its wording can carry OCR errors even where the checker passes.

| Siglum | Work | File | OCR |
|---|---|---|---|
| NaD | Narzißmus als Doppelrichtung (1921) | narzissmus-als-doppelrichtung-1921.pg35636.de.txt | no |
| Erotik | Die Erotik (1910) | die-erotik-1910.de.txt (one paragraph per line) | no |
| JdJ | Jesus der Jude (1896) | jesus-der-jude-1896.ocr.de.txt | **OCR** |
| TW | Zum Typus Weib (1914) | zum-typus-weib-1914.imago.ocr.de.txt | **OCR** |
| Ibsen | Henrik Ibsens Frauengestalten (1892, 2nd ed. 1906) | henrik-ibsens-frauengestalten-1892-2aufl1906.ocr.de.txt | **OCR** |
| Ketz | Ketzereien gegen die moderne Frau (1899) | ketzereien-gegen-die-moderne-frau-1899.sophie.de.txt | no |
| NiW | Friedrich Nietzsche in seinen Werken (1894) | friedrich-nietzsche-in-seinen-werken-1894.pg50525.de.txt | no |
| LR | Lebensrückblick (1951) | lebensrueckblick-1951.de.txt | no |
| MDF | Mein Dank an Freud (1931) | mein-dank-an-freud-1931.ocr.de.txt | **OCR** |
| KuG | Im Kampf um Gott (1885) | im-kampf-um-gott-1885.ocr.de.txt | **OCR** |
| Fen | Fenitschka (1898) | fenitschka-eine-ausschweifung-1898.de.txt | no |
| Rilke | Rainer Maria Rilke (1928) | rainer-maria-rilke-1928.ocr.de.txt | **OCR** |

**LR caveat.** *Lebensrückblick* was published posthumously in 1951. Ernst Pfeiffer edited it from her manuscripts, so its wording and arrangement are partly an editor's. The book says this wherever LR is used. LR shows how she remembered and read; it is never used to settle an argument of his.

The following works were **not** used: *In der Schule bei Freud* and the unmapped corpus texts (e.g. "Anal" und "Sexual", Gedanken über das Liebesproblem, Vom frühen Gottesdienst).

English renderings of her German (‘…’ after each »…«) are my own translations.

## Papers (quoted through the source texts in `/workspace/beyond-alignment/src/`)
Each paper quotation is checked against the page text of the source file.
- **Sharma 2023**: Sharma et al., "Towards Understanding Sycophancy in Language Models", arXiv:2310.13548. Page 1 is quoted.
- **Perez 2022**: Perez et al., "Discovering Language Model Behaviors with Model-Written Evaluations", arXiv:2212.09251. Page 1 is quoted. The source has a curly apostrophe and a two-column line break, so the quote uses "LM’s" and an ellipsis.
- **Ouyang 2022**: Ouyang et al., "Training language models to follow instructions with human feedback", arXiv:2203.02155. Page 18 is quoted.
- **Bai 2022b**: Bai et al., "Constitutional AI: Harmlessness from AI Feedback", arXiv:2212.08073. Page 3 is quoted.
- **Wei 2023**: Wei, Haghtalab and Steinhardt, "Jailbroken: How Does LLM Safety Training Fail?", arXiv:2307.02483. Page 2 is quoted.
- **West 2019**: West, Kraut and Chew, *I'd Blush if I Could* (UNESCO / EQUALS, 2019). Page 116 is quoted.

## Checking
- `tools/quotecheck.py` writes `quote-check.json`, and `quote-check.md` summarizes it.
- `tools/counts.py` writes `counts.md`.
