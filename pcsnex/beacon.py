"""Connessioni periodiche ("beaconing"): un programma che contatta la stessa destinazione a intervalli regolari.

È il comportamento tipico di malware che "chiama casa" (C2), ma anche di telemetria, tracker e
aggiornamenti in background. Per ogni coppia (programma, destinazione) si guardano gli istanti di
apertura delle connessioni: con almeno MIN_CONN connessioni, un intervallo medio fra MIN_GAP e
MAX_GAP secondi e intervalli molto simili fra loro (coefficiente di variazione basso), è un beacon.
"""
from __future__ import annotations

import statistics
from dataclasses import dataclass

MIN_CONN = 5
MIN_GAP = 5.0          # sotto: raffiche normali (pagine web, download a pezzi)
MAX_GAP = 3600.0
MAX_CV = 0.2           # deviazione standard / media degli intervalli
MERGE = 1.5            # aperture entro 1,5 s contano come una sola (più socket aperti insieme)


@dataclass
class Beacon:
    app: str
    dest: str
    count: int
    period: float          # secondi
    jitter: float          # coefficiente di variazione (0 = perfettamente regolare)
    last_conn: object      # ultima connessione (per l'alert: IP, porta)


def detect(conns, label_of) -> list[Beacon]:
    """conns: Connection del Monitor; label_of(c) -> nome della destinazione."""
    groups: dict[tuple[str, str], list] = {}
    for c in conns:
        if c.dst_port == 53 or c.host_src == "dns-query":
            continue
        groups.setdefault((c.app, label_of(c)), []).append(c)
    out = []
    for (app, dest), cs in groups.items():
        if len(cs) < MIN_CONN:
            continue
        cs.sort(key=lambda c: c.ts)
        starts = []
        for c in cs:
            if not starts or c.ts - starts[-1] > MERGE:
                starts.append(c.ts)
        if len(starts) < MIN_CONN:
            continue
        gaps = [b - a for a, b in zip(starts, starts[1:])][-30:]
        mean = statistics.fmean(gaps)
        if not MIN_GAP <= mean <= MAX_GAP:
            continue
        cv = statistics.pstdev(gaps) / mean if mean else 1.0
        if cv <= MAX_CV:
            out.append(Beacon(app, dest, len(starts), mean, cv, cs[-1]))
    return out


def describe(period: float) -> str:
    if period < 90:
        return f"{period:.0f} s"
    if period < 5400:
        return f"{period / 60:.1f} min"
    return f"{period / 3600:.1f} h"
