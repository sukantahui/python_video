import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths
ROOT_DIR = setup_project_paths()

from pathlib import Path
import wave
import numpy as np
from scipy.signal import butter, sosfilt

SAMPLE_RATE = 44100


def _lowpass(audio: np.ndarray, cutoff_hz: float, order: int = 2) -> np.ndarray:
    sos = butter(order, cutoff_hz, btype="low", fs=SAMPLE_RATE, output="sos")
    return sosfilt(sos, audio, axis=0)


def _felt_piano_note(
    freq: float,
    start: float,
    total_samples: int,
    amp: float = 0.28,
    dur: float = 4.2,
    pan: float = 0.0,
) -> np.ndarray:
    """Synthesize a warm, mellow felt-piano note with trichord unison detuning."""
    n = int(dur * SAMPLE_RATE)
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE

    # Soft felt-hammer onset (20ms raised cosine) + natural two-stage string decay
    attack_n = int(0.020 * SAMPLE_RATE)
    base_env = 0.65 * np.exp(-0.85 * t) + 0.35 * np.exp(-2.6 * t)
    base_env[:attack_n] *= 0.5 * (1.0 - np.cos(np.pi * np.arange(attack_n) / attack_n))

    # Trichord string unison detune + fast-decaying warm harmonics
    partials = [
        (1, 1.00, 0.0),
        (2, 0.34, 1.1),
        (3, 0.11, 2.2),
        (4, 0.035, 3.5),
    ]
    detunes = (-0.16, 0.0, 0.16)

    sig = np.zeros(n, dtype=np.float64)
    for k, w, extra_damp in partials:
        part_env = base_env * np.exp(-extra_damp * t)
        chord_sum = np.zeros(n, dtype=np.float64)
        for df in detunes:
            chord_sum += np.sin(2.0 * np.pi * (freq * k + df * k) * t)
        sig += (w / len(detunes)) * part_env * chord_sum

    # Soft felt warmth filter (removes all digital edge)
    cutoff = min(1600.0, max(700.0, freq * 3.8))
    sig = _lowpass(sig * amp, cutoff_hz=cutoff, order=2)

    angle = (pan + 1.0) * (np.pi / 4.0)
    stereo = np.stack([sig * np.cos(angle), sig * np.sin(angle)], axis=1)

    out = np.zeros((total_samples, 2), dtype=np.float64)
    s0 = int(start * SAMPLE_RATE)
    s1 = min(s0 + n, total_samples)
    if s0 < total_samples:
        out[s0:s1] = stereo[: s1 - s0]
    return out


def _apply_acoustic_reverb(audio: np.ndarray) -> np.ndarray:
    """Apply a natural, warm room-to-hall stereo reverb."""
    wet = np.zeros_like(audio)
    taps = [
        (0.055, 0.24, True),
        (0.115, 0.19, False),
        (0.195, 0.14, True),
        (0.295, 0.10, False),
        (0.420, 0.06, True),
        (0.560, 0.035, False),
    ]
    for delay_sec, gain, swap in taps:
        shift = int(delay_sec * SAMPLE_RATE)
        if shift < len(audio):
            delayed = audio[:-shift]
            if swap:
                delayed = delayed[:, ::-1]
            wet[shift:] += gain * delayed
    return audio + _lowpass(wet, cutoff_hz=1800.0)


def _render_piano_track(
    notes: list[tuple[float, float, float, float]],
    output_path: Path,
    duration: float,
    fade_out_s: float = 2.0,
) -> Path:
    """Render a list of (freq_hz, start_s, amp, pan) felt-piano notes to a stereo WAV."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    total_samples = int(duration * SAMPLE_RATE)
    mix = np.zeros((total_samples, 2), dtype=np.float64)

    for freq, start, amp, pan in notes:
        mix += _felt_piano_note(freq, start, total_samples, amp=amp, dur=4.4, pan=pan)

    mix = _apply_acoustic_reverb(mix)

    in_n = int(0.3 * SAMPLE_RATE)
    out_n = min(int(fade_out_s * SAMPLE_RATE), total_samples // 2)
    mix[:in_n, :] *= (0.5 * (1.0 - np.cos(np.pi * np.arange(in_n) / in_n)))[:, None]
    mix[-out_n:, :] *= (0.5 * (1.0 + np.cos(np.pi * np.arange(out_n) / out_n)))[:, None]

    peak = np.max(np.abs(mix))
    if peak > 0:
        mix = mix * (0.70 / peak)

    pcm = np.clip(mix * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(str(output_path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(pcm.tobytes())

    return output_path


def generate_intro_music(output_path: Path, duration: float = 12.5) -> Path:
    """Generate a 12.5s warm, ear-soothing felt-piano track for YouTubeIntro."""
    notes = [
        # Bar 1: Cmaj9 (warm opening as logo halo emerges)
        (130.81, 0.20, 0.30, -0.25),  # C3
        (196.00, 0.75, 0.24, -0.10),  # G3
        (329.63, 1.35, 0.23, 0.12),   # E4
        (246.94, 1.95, 0.22, -0.05),  # B3
        (293.66, 2.55, 0.24, 0.20),   # D4
        # Bar 2: Am9 (ripple bloom)
        (110.00, 3.25, 0.30, -0.25),  # A2
        (164.81, 3.80, 0.24, -0.08),  # E3
        (246.94, 4.35, 0.22, 0.10),   # B3
        (261.63, 4.95, 0.23, -0.05),  # C4
        (392.00, 5.55, 0.24, 0.22),   # G4
        # Bar 3: Fmaj9 ("Coder & AccoTax" reveal)
        (87.31,  6.25, 0.29, -0.22),  # F2
        (130.81, 6.75, 0.25, -0.08),  # C3
        (220.00, 7.25, 0.24, 0.08),   # A3
        (329.63, 7.80, 0.25, 0.18),   # E4
        (293.66, 8.40, 0.22, -0.10),  # D4
        # Bar 4: Cmaj9 resolution (calm breathing rest)
        (130.81, 9.10, 0.30, -0.15),  # C3
        (196.00, 9.45, 0.22, 0.05),   # G3
        (293.66, 9.85, 0.22, -0.05),  # D4
        (329.63, 10.25, 0.24, 0.15),  # E4
        (392.00, 10.70, 0.18, 0.00),  # G4
    ]
    return _render_piano_track(notes, output_path, duration=duration, fade_out_s=2.0)


def generate_full_intro_music(output_path: Path, duration: float = 23.2) -> Path:
    """Generate a 23.2s warm felt-piano track synced to YouTubeIntroFull."""
    notes = [
        # Act 1 & 2 (0.0 - 4.2s): Logo creation on left (Cmaj9 -> G6)
        (130.81, 0.12, 0.29, -0.24),  # C3
        (196.00, 0.70, 0.23, -0.10),  # G3
        (246.94, 1.35, 0.22, 0.05),   # B3
        (293.66, 2.00, 0.23, 0.14),   # D4
        (329.63, 2.70, 0.24, -0.05),  # E4
        (392.00, 3.45, 0.23, 0.18),   # G4
        # Act 3 & 4 (4.2 - 9.7s): Scattered dots -> dotted portrait (Am9 -> Fmaj9 -> G6)
        (110.00, 4.20, 0.30, -0.22),  # A2
        (164.81, 4.80, 0.24, -0.08),  # E3
        (246.94, 5.40, 0.22, 0.10),   # B3
        (261.63, 6.00, 0.23, -0.05),  # C4
        (87.31,  6.65, 0.29, -0.20),  # F2
        (130.81, 7.25, 0.24, -0.05),  # C3
        (220.00, 7.85, 0.24, 0.12),   # A3
        (98.00,  8.50, 0.27, -0.15),  # G2
        (293.66, 9.05, 0.23, 0.10),   # D4
        # Act 5 & 6 (9.7 - 12.2s): "Coder & AccoTax" + "Since 1998" reveal (Cmaj9)
        (130.81, 9.70, 0.29, -0.14),  # C3
        (196.00, 10.25, 0.23, 0.06),  # G3
        (293.66, 10.80, 0.22, -0.05), # D4
        (329.63, 11.40, 0.24, 0.14),  # E4
        # Act 7 (12.2 - 17.4s): Very slow transition from dotted to normal portrait (Fmaj9 -> Cmaj9)
        (87.31,  12.20, 0.29, -0.20), # F2
        (130.81, 12.85, 0.23, -0.05), # C3
        (220.00, 13.50, 0.22, 0.10),  # A3
        (329.63, 14.15, 0.24, 0.16),  # E4
        (130.81, 14.90, 0.28, -0.14), # C3
        (246.94, 15.55, 0.22, 0.05),  # B3
        (293.66, 16.20, 0.23, -0.05), # D4
        (392.00, 16.80, 0.22, 0.14),  # G4
        # Act 8 & 9 (17.4 - 23.2s): Scatter & dissolve portrait, center logo (Am9 -> Cmaj9)
        (110.00, 17.45, 0.29, -0.18), # A2
        (164.81, 18.10, 0.22, -0.06), # E3
        (246.94, 18.75, 0.21, 0.08),  # B3
        (130.81, 19.45, 0.30, -0.12), # C3 (logo centers)
        (196.00, 20.00, 0.23, 0.05),  # G3
        (293.66, 20.55, 0.22, -0.05), # D4
        (329.63, 21.10, 0.24, 0.12),  # E4
        (523.25, 21.65, 0.16, 0.00),  # C5 gentle final chime
    ]
    return _render_piano_track(notes, output_path, duration=duration, fade_out_s=2.4)


def generate_standard_intro_music(output_path: Path, duration: float = 8.5) -> Path:
    """Generate an 8.5s crisp, warm felt-piano track synced to standard YouTubeIntroFull."""
    notes = [
        # Act 1 (0.0 - 1.5s): Logo bloom (Cmaj9)
        (130.81, 0.08, 0.29, -0.22),  # C3
        (196.00, 0.42, 0.23, -0.08),  # G3
        (246.94, 0.78, 0.22,  0.08),  # B3
        (329.63, 1.15, 0.24,  0.16),  # E4
        # Act 2 & 3 (1.5 - 4.4s): Dotted portrait -> Brand + website lock-in (Am9 -> Fmaj9)
        (110.00, 1.55, 0.29, -0.20),  # A2
        (164.81, 1.95, 0.23, -0.05),  # E3
        (261.63, 2.38, 0.22,  0.10),  # C4
        (392.00, 2.82, 0.23,  0.18),  # G4
        (87.31,  3.25, 0.28, -0.18),  # F2
        (220.00, 3.65, 0.24,  0.00),  # A3
        (293.66, 4.05, 0.24,  0.12),  # D4
        # Act 4 & 5 (4.4 - 7.7s): Smooth portrait -> scatter out & logo center (G6 -> Cmaj9)
        (98.00,  4.45, 0.27, -0.16),  # G2
        (246.94, 4.90, 0.23,  0.05),  # B3
        (329.63, 5.35, 0.24,  0.15),  # E4
        (130.81, 5.95, 0.30, -0.12),  # C3 (scatter & center logo)
        (196.00, 6.40, 0.23,  0.04),  # G3
        (293.66, 6.85, 0.22, -0.04),  # D4
        (523.25, 7.30, 0.17,  0.05),  # C5 gentle final chime
    ]
    return _render_piano_track(notes, output_path, duration=duration, fade_out_s=1.5)


def generate_xmas_music(output_path: Path, duration: float = 13.5) -> Path:
    """Generate a 13.5s warm felt-piano 'We Wish You a Merry Christmas' track."""
    notes = [
        # Phrase 1 (0.2 - 3.5s): "We wish you a Merry Christmas"
        (196.00, 0.25, 0.24, -0.10),  # G3
        (130.81, 0.70, 0.28, -0.22),  # C3 bass
        (261.63, 0.70, 0.25, 0.05),   # C4
        (261.63, 1.25, 0.22, 0.08),   # C4
        (293.66, 1.55, 0.22, 0.12),   # D4
        (261.63, 1.85, 0.22, 0.05),   # C4
        (246.94, 2.15, 0.21, -0.05),  # B3
        (87.31,  2.45, 0.28, -0.20),  # F2 bass
        (220.00, 2.45, 0.24, 0.00),   # A3
        (220.00, 3.00, 0.22, 0.05),   # A3
        # Phrase 2 (3.5 - 6.7s): "We wish you a Merry Christmas"
        (220.00, 3.50, 0.22, -0.08),  # A3
        (146.83, 3.95, 0.27, -0.20),  # D3 bass
        (293.66, 3.95, 0.25, 0.08),   # D4
        (293.66, 4.50, 0.22, 0.10),   # D4
        (329.63, 4.80, 0.22, 0.15),   # E4
        (293.66, 5.10, 0.22, 0.08),   # D4
        (261.63, 5.40, 0.22, 0.00),   # C4
        (98.00,  5.70, 0.28, -0.18),  # G2 bass
        (246.94, 5.70, 0.24, -0.05),  # B3
        (196.00, 6.25, 0.22, 0.05),   # G3
        # Phrase 3 (6.7 - 10.2s): "We wish you a Merry Christmas"
        (196.00, 6.75, 0.22, -0.08),  # G3
        (110.00, 7.20, 0.28, -0.20),  # A2 bass
        (329.63, 7.20, 0.25, 0.12),   # E4
        (329.63, 7.80, 0.22, 0.15),   # E4
        (349.23, 8.15, 0.23, 0.18),   # F4
        (329.63, 8.50, 0.22, 0.12),   # E4
        (293.66, 8.85, 0.22, 0.05),   # D4
        (87.31,  9.20, 0.27, -0.18),  # F2 bass
        (261.63, 9.20, 0.24, 0.00),   # C4
        (220.00, 9.70, 0.21, -0.05),  # A3
        # Phrase 4 (10.2 - 13.5s): "and a Happy New Year" (C major resolution)
        (98.00,  10.20, 0.26, -0.15), # G2 bass
        (196.00, 10.20, 0.22, 0.00),  # G3
        (220.00, 10.60, 0.23, 0.05),  # A3
        (293.66, 11.00, 0.23, 0.10),  # D4
        (246.94, 11.40, 0.22, -0.05), # B3
        (130.81, 11.80, 0.30, -0.15), # C3 final chord
        (261.63, 11.83, 0.25, 0.05),  # C4
        (329.63, 11.87, 0.22, 0.14),  # E4
        (523.25, 11.93, 0.16, 0.00),  # C5 sparkle
    ]
    return _render_piano_track(notes, output_path, duration=duration, fade_out_s=1.8)


def generate_showcase_music(output_path: Path, duration: float = 15.1) -> Path:
    """Generate a 15.1s warm felt-piano track synced to LogoShowcase."""
    notes = [
        # Act 1 (0.0 - 2.8s): Concentric ripple (Cmaj9)
        (130.81, 0.15, 0.30, -0.25),  # C3
        (196.00, 0.70, 0.24, -0.10),  # G3
        (246.94, 1.25, 0.22, 0.05),   # B3
        (293.66, 1.80, 0.23, 0.15),   # D4
        (329.63, 2.35, 0.24, -0.05),  # E4
        # Act 2 (2.8 - 6.3s): Swirl lock-in (Am9)
        (110.00, 2.95, 0.30, -0.25),  # A2
        (164.81, 3.55, 0.24, -0.08),  # E3
        (246.94, 4.15, 0.22, 0.10),   # B3
        (261.63, 4.75, 0.23, -0.05),  # C4
        (392.00, 5.35, 0.24, 0.20),   # G4
        (329.63, 5.90, 0.22, -0.10),  # E4
        # Act 3 (6.3 - 9.8s): Color bloom & aura (Fmaj9)
        (87.31,  6.40, 0.29, -0.22),  # F2
        (130.81, 6.95, 0.25, -0.08),  # C3
        (196.00, 7.50, 0.23, 0.06),   # G3
        (220.00, 8.05, 0.24, 0.14),   # A3
        (329.63, 8.65, 0.25, 0.20),   # E4
        (392.00, 9.20, 0.24, -0.05),  # G4 (aura pulse)
        # Act 4 (9.8 - 15.1s): Lift & "Coder & AccoTax" reveal (G6 -> Cmaj9)
        (98.00,  9.85, 0.28, -0.20),  # G2
        (146.83, 10.35, 0.23, -0.05), # D3
        (246.94, 10.85, 0.23, 0.10),  # B3
        (130.81, 11.40, 0.30, -0.15), # C3
        (196.00, 11.80, 0.23, 0.05),  # G3
        (293.66, 12.20, 0.22, -0.05), # D4
        (329.63, 12.60, 0.24, 0.15),  # E4
        (523.25, 13.05, 0.17, 0.00),  # C5 gentle final chime
    ]
    return _render_piano_track(notes, output_path, duration=duration, fade_out_s=2.2)


def generate_portrait_music(output_path: Path, duration: float = 10.7) -> Path:
    """Generate a 10.7s warm felt-piano track synced to DotPortrait."""
    notes = [
        # Act 1 (0.0 - 1.2s): Scattered particles appear (Cmaj9)
        (130.81, 0.10, 0.28, -0.22),  # C3
        (196.00, 0.55, 0.22, 0.10),   # G3
        # Act 2 (1.2 - 7.2s): Swirling dot assembly (Am9 -> Fmaj9 -> G6)
        (110.00, 1.25, 0.29, -0.24),  # A2
        (164.81, 1.80, 0.23, -0.08),  # E3
        (246.94, 2.35, 0.22, 0.12),   # B3
        (261.63, 2.95, 0.23, -0.05),  # C4
        (392.00, 3.55, 0.24, 0.20),   # G4
        (87.31,  4.20, 0.29, -0.22),  # F2
        (130.81, 4.75, 0.24, -0.06),  # C3
        (220.00, 5.30, 0.23, 0.10),   # A3
        (329.63, 5.90, 0.25, 0.18),   # E4
        (293.66, 6.50, 0.24, -0.08),  # D4
        # Act 3 (7.2 - 10.7s): Portrait locks in + rim reveal (Cmaj9 resolution)
        (130.81, 7.20, 0.30, -0.14),  # C3
        (196.00, 7.60, 0.23, 0.06),   # G3
        (293.66, 8.00, 0.22, -0.05),  # D4
        (329.63, 8.40, 0.25, 0.14),   # E4
        (523.25, 8.85, 0.17, 0.00),   # C5 gentle final chime
    ]
    return _render_piano_track(notes, output_path, duration=duration, fade_out_s=2.0)


def generate_full_intro_music(output_path: Path, duration: float = 23.2) -> Path:
    """Generate a 23.2s warm felt-piano track synced to YouTubeIntroFull."""
    notes = [
        # Act 1 & 2 (0.0 - 4.2s): Logo creation on left (Cmaj9 -> G6)
        (130.81, 0.12, 0.29, -0.24),  # C3
        (196.00, 0.70, 0.23, -0.10),  # G3
        (246.94, 1.35, 0.22, 0.05),   # B3
        (293.66, 2.00, 0.23, 0.14),   # D4
        (329.63, 2.70, 0.24, -0.05),  # E4
        (392.00, 3.45, 0.23, 0.18),   # G4
        # Act 3 & 4 (4.2 - 9.7s): Scattered dots -> dotted portrait (Am9 -> Fmaj9 -> G6)
        (110.00, 4.20, 0.30, -0.22),  # A2
        (164.81, 4.80, 0.24, -0.08),  # E3
        (246.94, 5.40, 0.22, 0.10),   # B3
        (261.63, 6.00, 0.23, -0.05),  # C4
        (87.31,  6.65, 0.29, -0.20),  # F2
        (130.81, 7.25, 0.24, -0.05),  # C3
        (220.00, 7.85, 0.24, 0.12),   # A3
        (98.00,  8.50, 0.27, -0.15),  # G2
        (293.66, 9.05, 0.23, 0.10),   # D4
        # Act 5 & 6 (9.7 - 12.2s): "Coder & AccoTax" + "Since 1998" reveal (Cmaj9)
        (130.81, 9.70, 0.29, -0.14),  # C3
        (196.00, 10.25, 0.23, 0.06),  # G3
        (293.66, 10.80, 0.22, -0.05), # D4
        (329.63, 11.40, 0.24, 0.14),  # E4
        # Act 7 (12.2 - 17.4s): Very slow transition from dotted to normal portrait (Fmaj9 -> Cmaj9)
        (87.31,  12.20, 0.29, -0.20), # F2
        (130.81, 12.85, 0.23, -0.05), # C3
        (220.00, 13.50, 0.22, 0.10),  # A3
        (329.63, 14.15, 0.24, 0.16),  # E4
        (130.81, 14.90, 0.28, -0.14), # C3
        (246.94, 15.55, 0.22, 0.05),  # B3
        (293.66, 16.20, 0.23, -0.05), # D4
        (392.00, 16.80, 0.22, 0.14),  # G4
        # Act 8 & 9 (17.4 - 23.2s): Scatter & dissolve portrait, center logo (Am9 -> Cmaj9)
        (110.00, 17.45, 0.29, -0.18), # A2
        (164.81, 18.10, 0.22, -0.06), # E3
        (246.94, 18.75, 0.21, 0.08),  # B3
        (130.81, 19.45, 0.30, -0.12), # C3 (logo centers)
        (196.00, 20.00, 0.23, 0.05),  # G3
        (293.66, 20.55, 0.22, -0.05), # D4
        (329.63, 21.10, 0.24, 0.12),  # E4
        (523.25, 21.65, 0.16, 0.00),  # C5 gentle final chime
    ]
    return _render_piano_track(notes, output_path, duration=duration, fade_out_s=2.4)


def generate_standard_intro_music(output_path: Path, duration: float = 8.5) -> Path:
    """Generate an 8.5s crisp, warm felt-piano track synced to standard YouTubeIntroFull."""
    notes = [
        # Act 1 (0.0 - 1.5s): Logo bloom (Cmaj9)
        (130.81, 0.08, 0.29, -0.22),  # C3
        (196.00, 0.42, 0.23, -0.08),  # G3
        (246.94, 0.78, 0.22,  0.08),  # B3
        (329.63, 1.15, 0.24,  0.16),  # E4
        # Act 2 & 3 (1.5 - 4.4s): Dotted portrait -> Brand + website lock-in (Am9 -> Fmaj9)
        (110.00, 1.55, 0.29, -0.20),  # A2
        (164.81, 1.95, 0.23, -0.05),  # E3
        (261.63, 2.38, 0.22,  0.10),  # C4
        (392.00, 2.82, 0.23,  0.18),  # G4
        (87.31,  3.25, 0.28, -0.18),  # F2
        (220.00, 3.65, 0.24,  0.00),  # A3
        (293.66, 4.05, 0.24,  0.12),  # D4
        # Act 4 & 5 (4.4 - 7.7s): Smooth portrait -> scatter out & logo center (G6 -> Cmaj9)
        (98.00,  4.45, 0.27, -0.16),  # G2
        (246.94, 4.90, 0.23,  0.05),  # B3
        (329.63, 5.35, 0.24,  0.15),  # E4
        (130.81, 5.95, 0.30, -0.12),  # C3 (scatter & center logo)
        (196.00, 6.40, 0.23,  0.04),  # G3
        (293.66, 6.85, 0.22, -0.04),  # D4
        (523.25, 7.30, 0.17,  0.05),  # C5 gentle final chime
    ]
    return _render_piano_track(notes, output_path, duration=duration, fade_out_s=1.5)


def generate_xmas_music(output_path: Path, duration: float = 13.5) -> Path:
    """Generate a 13.5s warm felt-piano 'We Wish You a Merry Christmas' track."""
    notes = [
        # Phrase 1 (0.2 - 3.5s): "We wish you a Merry Christmas"
        (196.00, 0.25, 0.24, -0.10),  # G3
        (130.81, 0.70, 0.28, -0.22),  # C3 bass
        (261.63, 0.70, 0.25, 0.05),   # C4
        (261.63, 1.25, 0.22, 0.08),   # C4
        (293.66, 1.55, 0.22, 0.12),   # D4
        (261.63, 1.85, 0.22, 0.05),   # C4
        (246.94, 2.15, 0.21, -0.05),  # B3
        (87.31,  2.45, 0.28, -0.20),  # F2 bass
        (220.00, 2.45, 0.24, 0.00),   # A3
        (220.00, 3.00, 0.22, 0.05),   # A3
        # Phrase 2 (3.5 - 6.7s): "We wish you a Merry Christmas"
        (220.00, 3.50, 0.22, -0.08),  # A3
        (146.83, 3.95, 0.27, -0.20),  # D3 bass
        (293.66, 3.95, 0.25, 0.08),   # D4
        (293.66, 4.50, 0.22, 0.10),   # D4
        (329.63, 4.80, 0.22, 0.15),   # E4
        (293.66, 5.10, 0.22, 0.08),   # D4
        (261.63, 5.40, 0.22, 0.00),   # C4
        (98.00,  5.70, 0.28, -0.18),  # G2 bass
        (246.94, 5.70, 0.24, -0.05),  # B3
        (196.00, 6.25, 0.22, 0.05),   # G3
        # Phrase 3 (6.7 - 10.2s): "We wish you a Merry Christmas"
        (196.00, 6.75, 0.22, -0.08),  # G3
        (110.00, 7.20, 0.28, -0.20),  # A2 bass
        (329.63, 7.20, 0.25, 0.12),   # E4
        (329.63, 7.80, 0.22, 0.15),   # E4
        (349.23, 8.15, 0.23, 0.18),   # F4
        (329.63, 8.50, 0.22, 0.12),   # E4
        (293.66, 8.85, 0.22, 0.05),   # D4
        (87.31,  9.20, 0.27, -0.18),  # F2 bass
        (261.63, 9.20, 0.24, 0.00),   # C4
        (220.00, 9.70, 0.21, -0.05),  # A3
        # Phrase 4 (10.2 - 13.5s): "and a Happy New Year" (C major resolution)
        (98.00,  10.20, 0.26, -0.15), # G2 bass
        (196.00, 10.20, 0.22, 0.00),  # G3
        (220.00, 10.60, 0.23, 0.05),  # A3
        (293.66, 11.00, 0.23, 0.10),  # D4
        (246.94, 11.40, 0.22, -0.05), # B3
        (130.81, 11.80, 0.30, -0.15), # C3 final chord
        (261.63, 11.83, 0.25, 0.05),  # C4
        (329.63, 11.87, 0.22, 0.14),  # E4
        (523.25, 11.93, 0.16, 0.00),  # C5 sparkle
    ]
    return _render_piano_track(notes, output_path, duration=duration, fade_out_s=1.8)


if __name__ == "__main__":
    out = generate_intro_music(Path("media/audio/youtube_intro.wav"))
    print(f"Generated {out}")
