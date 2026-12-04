# medieval-tech

A coded inventory of 45 technologies, implements and institutions from Irfan Habib, *Technology in Medieval India c. 650–1750*, chapter 3 (pp. 85–112, except pp. 108 and 110, not yet coded). Each row records what happened in India (Adopted, Partial or slow, Substituted, Not adopted, etc.), Habib's pages, origin, channel and his stated explanation. Rows C3-01 to C3-25 are the military subset.

This is content analysis of one secondary source, not archival research. Habib is the only source.

## Layout
- `data/raw/habib_ch3_coded.csv`: the hand-coded data, exactly as in the Google/Claude sheet (inputs only).
- `data/processed/technologies.csv`: the same plus computed `Lag min`, `Lag max` and `Presence in India`. Already built; committed.
- `src/clean.py`: raw to processed (recomputes lags, validates labels and IDs).
- `src/analyze.py`: tables and charts into `output/`.

Run: `make setup && make all` (or `pip install -r requirements.txt`, then `python src/clean.py`, `python src/analyze.py`).
The CSVs are UTF-8 with a byte-order mark so Excel shows the diacritics; read with `encoding="utf-8-sig"`.

## Codebook
- **Outcome**: Adopted; Adapted or improved; Indigenous innovation; Partial or slow; Retained older tech; Substituted; Not adopted; Introduced by invaders.
- **Presence in India**: Absent = Not adopted; Partial = Partial or slow; Substituted = Substituted; everything else Present.
- **Year elsewhere / India: first / India: latest alt.**: Habib's dates of first notice. Coarse; some years are my coding of phrases like '13th c.' (flagged in Notes). Alt. is used where Habib reports a dispute.
- **Lag min / max**: India first minus year elsewhere (max uses the alt. year). Negative = India first. Rows dated only by a 1666/1677 request or complaint have no lag.
- **Dating precision**: Exact / Approx / Coarse / Disputed / None stated.

## Known limits
- One first-notice date per technology and only for India: no diffusion curves, no causal claims.
- Telescope lag reflects recognition only; absence in art is weak evidence of absence in use.
- Next: pp. 108, 110, 112 onward; a reason-type column for partial and substituted cases; double-coding a sample.
