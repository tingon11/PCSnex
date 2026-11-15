"""Posizione del PC dal servizio di localizzazione di Windows (Wi-Fi, GPS se c'è, rete).

Al posto della posizione GPS del telefono (DroidSnex) si chiede a Windows, con la classe .NET
System.Device.Location.GeoCoordinateWatcher lanciata da PowerShell: niente dipendenze, niente rete
verso terzi da parte di PCSnex. Serve che in Impostazioni > Privacy e sicurezza > Posizione siano
attivi "Servizi di localizzazione" e "Consenti alle app desktop di accedere alla posizione".
È molto più precisa del rilevamento dall'IP pubblico (tipicamente 20-150 m con il Wi-Fi).
"""
from __future__ import annotations

import os
import subprocess
from dataclasses import dataclass

SCRIPT = r"""
Add-Type -AssemblyName System.Device
$w = New-Object System.Device.Location.GeoCoordinateWatcher('High')
$w.Start()
$t = 0
while (($w.Status -ne 'Ready') -and ($w.Permission -ne 'Denied') -and ($t -lt 200)) { Start-Sleep -Milliseconds 100; $t++ }
if ($w.Permission -eq 'Denied') { 'DENIED'; exit }
$c = $w.Position.Location
if ($c.IsUnknown) { 'UNKNOWN:' + $w.Status } else {
  [string]::Format([cultureinfo]::InvariantCulture, 'OK;{0};{1};{2}', $c.Latitude, $c.Longitude, $c.HorizontalAccuracy) }
$w.Stop()
"""


class LocationError(RuntimeError):
    pass


@dataclass
class Fix:
    lat: float
    lon: float
    accuracy: float | None


def locate(timeout: float = 30.0) -> Fix:
    """Posizione attuale del PC. LocationError (con un messaggio in italiano da tradurre) se non disponibile."""
    if os.name != "nt":
        raise LocationError("la localizzazione di Windows non è disponibile su questo sistema")
    flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    try:
        out = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass",
                              "-Command", SCRIPT], capture_output=True, text=True, timeout=timeout,
                             creationflags=flags).stdout.strip()
    except (OSError, subprocess.TimeoutExpired) as e:
        raise LocationError(f"servizio di localizzazione non raggiungibile: {e}") from e
    last = out.splitlines()[-1].strip() if out else ""
    if last == "DENIED":
        raise LocationError("accesso alla posizione negato: attiva in Impostazioni > Privacy e sicurezza > Posizione "
                            "i servizi di localizzazione e l'accesso per le app desktop")
    if not last.startswith("OK;"):
        raise LocationError("Windows non conosce la posizione (servizi di localizzazione spenti o nessun Wi-Fi vicino)")
    _ok, lat, lon, acc = last.split(";")
    try:
        accuracy = float(acc)
    except ValueError:
        accuracy = None
    return Fix(float(lat), float(lon), accuracy if accuracy and accuracy == accuracy else None)
