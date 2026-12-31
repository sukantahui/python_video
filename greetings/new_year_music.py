import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths

ROOT_DIR = setup_project_paths()

import wave
import numpy as np
from scipy.signal import butter, sosfilt

SAMPLE_RATE = 48000


def _lowpass(audio: np.ndarray, cutoff_hz: float, order: int = 2) -> np.ndarray:
    sos = butter(order, cutoff_hz, btype="low", fs=SAMPLE_RATE, output="sos")
    return sosfilt(sos, audio, axis=0)


def _felt_piano_note(
    freq: float,
    start: float,
    total_samples: int,
    amp: float = 0.26,
    dur: float = 4.4,
    pan: float = 0.0,
) -> np.ndarray:
    """Warm, mellow felt-piano note with soft trichord detuning."""
    n = int(dur * SAMPLE_RATE)
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE

    attack_n = max(1, int(0.022 * SAMPLE_RATE))
    base_env = 0.65 * np.exp(-0.82 * t) + 0.35 * np.exp(-2.4 * t)
    base_env[:attack_n] *= 0.5 * (1.0 - np.cos(np.pi * np.arange(attack_n) / attack_n))

    partials = [
        (1, 1.00, 0.0),
        (2, 0.32, 1.1),
        (3, 0.10, 2.3),
        (4, 0.03, 3.6),
    ]
    detunes = (-0.15, 0.0, 0.15)

    sig = np.zeros(n, dtype=np.float64)
    for k, w, extra_damp in partials:
        part_env = base_env * np.exp(-extra_damp * t)
        chord_sum = np.zeros(n, dtype=np.float64)
        for df in detunes:
            chord_sum += np.sin(2.0 * np.pi * (freq * k + df * k) * t)
        sig += (w / len(detunes)) * part_env * chord_sum

    cutoff = min(1900.0, max(750.0, freq * 3.8))
    sig = _lowpass(sig * amp, cutoff_hz=cutoff, order=2)

    angle = (pan + 1.0) * (np.pi / 4.0)
    stereo = np.stack([sig * np.cos(angle), sig * np.sin(angle)], axis=1)

    out = np.zeros((total_samples, 2), dtype=np.float64)
    s0 = int(start * SAMPLE_RATE)
    s1 = min(s0 + n, total_samples)
    if 0 <= s0 < total_samples and s1 > s0:
        out[s0:s1] = stereo[: s1 - s0]
    return out


def _celesta_chime(
    freq: float,
    start: float,
    total_samples: int,
    amp: float = 0.11,
    dur: float = 2.6,
    pan: float = 0.0,
) -> np.ndarray:
    """Airy, delicate music-box / celesta shimmer chime."""
    n = int(dur * SAMPLE_RATE)
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE

    attack_n = max(1, int(0.012 * SAMPLE_RATE))
    env = np.exp(-2.1 * t)
    env[:attack_n] *= 0.5 * (1.0 - np.cos(np.pi * np.arange(attack_n) / attack_n))

    sig = (
        0.78 * np.sin(2.0 * np.pi * freq * t)
        + 0.18 * np.sin(2.0 * np.pi * (freq * 2.0) * t) * np.exp(-3.0 * t)
        + 0.04 * np.sin(2.0 * np.pi * (freq * 3.0) * t) * np.exp(-4.5 * t)
    )
    sig = _lowpass(sig * env * amp, cutoff_hz=min(4200.0, freq * 4.2), order=2)

    angle = (pan + 1.0) * (np.pi / 4.0)
    stereo = np.stack([sig * np.cos(angle), sig * np.sin(angle)], axis=1)

    out = np.zeros((total_samples, 2), dtype=np.float64)
    s0 = int(start * SAMPLE_RATE)
    s1 = min(s0 + n, total_samples)
    if 0 <= s0 < total_samples and s1 > s0:
        out[s0:s1] = stereo[: s1 - s0]
    return out


def _warm_pad_chord(
    freqs: list[float],
    start: float,
    dur: float,
    total_samples: int,
    amp: float = 0.055,
) -> np.ndarray:
    """Ultra-soft sustained ambient pad swell for warmth underneath notes."""
    n = int(dur * SAMPLE_RATE)
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    env = np.sin(np.pi * np.clip(t / max(dur, 1e-6), 0.0, 1.0)) ** 1.35

    left = np.zeros(n, dtype=np.float64)
    right = np.zeros(n, dtype=np.float64)
    for idx, f in enumerate(freqs):
        det = 0.35 if idx % 2 == 0 else -0.35
        left += np.sin(2.0 * np.pi * (f - det) * t)
        right += np.sin(2.0 * np.pi * (f + det) * t)

    stereo = np.stack([left, right], axis=1) * (env[:, None] * amp / max(1, len(freqs)))
    stereo = _lowpass(stereo, cutoff_hz=900.0, order=2)

    out = np.zeros((total_samples, 2), dtype=np.float64)
    s0 = int(start * SAMPLE_RATE)
    s1 = min(s0 + n, total_samples)
    if 0 <= s0 < total_samples and s1 > s0:
        out[s0:s1] = stereo[: s1 - s0]
    return out


def _apply_acoustic_reverb(audio: np.ndarray) -> np.ndarray:
    """Natural warm hall reverb."""
    wet = np.zeros_like(audio)
    taps = [
        (0.058, 0.22, True),
        (0.120, 0.17, False),
        (0.205, 0.12, True),
        (0.310, 0.08, False),
        (0.440, 0.05, True),
    ]
    for delay_sec, gain, swap in taps:
        shift = int(delay_sec * SAMPLE_RATE)
        if shift < len(audio):
            delayed = audio[:-shift]
            if swap:
                delayed = delayed[:, ::-1]
            wet[shift:] += gain * delayed
    return audio + _lowpass(wet, cutoff_hz=2000.0)


def generate_new_year_music(output_path: Path, duration: float = 16.0) -> Path:
    """Generate a 16.0s 48kHz stereo light celebratory track for HappyNewYear2027."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    total_samples = int(round(duration * SAMPLE_RATE))
    mix = np.zeros((total_samples, 2), dtype=np.float64)

    # Gentle harmonic pad beds synced to visual acts
    pads = [
        ([130.81, 196.00, 246.94, 329.63], 0.05, 3.2, 0.050),  # Cmaj9 (2026 twilight)
        ([110.00, 164.81, 246.94, 261.63], 2.40, 3.0, 0.055),  # Am9 (midnight scatter)
        ([174.61, 220.00, 261.63, 329.63], 4.80, 3.0, 0.058),  # Fmaj7 (swirl -> 2027)
        ([196.00, 246.94, 293.66, 392.00], 7.00, 2.4, 0.058),  # G6 (2027 lock-in shimmer)
        ([130.81, 196.00, 261.63, 329.63], 8.60, 4.0, 0.062),  # Cmaj7 (Happy New Year)
        ([130.81, 196.00, 246.94, 329.63], 11.80, 4.2, 0.052), # Cmaj9 warm resolve
    ]
    for freqs, st, dur, amp in pads:
        mix += _warm_pad_chord(freqs, st, dur, total_samples, amp=amp)

    # Warm felt-piano arpeggio + joyful celebratory melody
    piano_notes = [
        # Act 1 (0.0 - 1.8s): "2026" shimmers in gently (Cmaj9)
        (130.81, 0.12, 0.28, -0.20),  # C3
        (196.00, 0.52, 0.22, -0.06),  # G3
        (246.94, 0.92, 0.21,  0.08),  # B3
        (329.63, 1.32, 0.23,  0.16),  # E4
        # Act 2 (1.8 - 4.2s): Cosmic scatter burst (Am9 -> Fmaj9)
        (110.00, 1.85, 0.29, -0.22),  # A2
        (164.81, 2.25, 0.23, -0.08),  # E3
        (261.63, 2.65, 0.22,  0.08),  # C4
        (392.00, 3.05, 0.24,  0.18),  # G4
        (329.63, 3.55, 0.22,  0.04),  # E4
        (293.66, 3.90, 0.22, -0.06),  # D4
        # Act 3 (4.2 - 7.8s): Spiral convergence -> "2027" lock-in (Fmaj9 -> G6 -> Cmaj9)
        (87.31,  4.25, 0.28, -0.20),  # F2
        (174.61, 4.65, 0.22, -0.06),  # F3
        (220.00, 5.05, 0.23,  0.06),  # A3
        (329.63, 5.45, 0.24,  0.16),  # E4
        (98.00,  5.95, 0.27, -0.18),  # G2
        (196.00, 6.35, 0.23, -0.04),  # G3
        (293.66, 6.75, 0.24,  0.08),  # D4
        (392.00, 7.15, 0.26,  0.18),  # G4
        (130.81, 7.50, 0.31, -0.14),  # C3 bright arrival!
        (523.25, 7.52, 0.22,  0.08),  # C5 bloom!
        # Act 4 (7.8 - 11.4s): "HAPPY NEW YEAR" joyful motif + fireworks
        (392.00, 8.10, 0.22, -0.08),  # G4
        (523.25, 8.50, 0.25,  0.05),  # C5
        (659.25, 8.95, 0.24,  0.15),  # E5
        (587.33, 9.45, 0.23,  0.06),  # D5
        (523.25, 9.95, 0.24, -0.04),  # C5
        (87.31,  10.35, 0.27, -0.18), # F2 warm foundation
        (440.00, 10.40, 0.23,  0.05), # A4
        (392.00, 10.90, 0.22, -0.06), # G4
        # Act 5 & 6 (11.4 - 16.0s): Warm wishes + Coder & AccoTax calm resolution
        (98.00,  11.45, 0.26, -0.16), # G2
        (293.66, 11.85, 0.22,  0.04), # D4
        (329.63, 12.25, 0.23,  0.12), # E4
        (130.81, 12.75, 0.30, -0.14), # C3 final chord
        (196.00, 12.78, 0.23,  0.00), # G3
        (329.63, 12.82, 0.23,  0.10), # E4
        (523.25, 13.30, 0.20,  0.00), # C5 gentle bell linger
    ]
    for freq, st, amp, pan in piano_notes:
        mix += _felt_piano_note(freq, st, total_samples, amp=amp, dur=4.2, pan=pan)

    # Light celebratory celesta sparkles during scatter, 2027 arrival & fireworks
    chimes = [
        (783.99,  2.70, 0.065, -0.25),  # G5 subtle scatter glint
        (1046.50, 3.10, 0.060,  0.25),  # C6
        (783.99,  6.85, 0.070, -0.20),  # G5 leading into 2027
        (987.77,  7.15, 0.075,  0.12),  # B5
        (1046.50, 7.52, 0.105,  0.00),  # C6 radiant 2027 lock chime
        (1318.51, 7.68, 0.085,  0.22),  # E6 shimmer
        (1046.50, 9.00, 0.070, -0.22),  # C6 firework 1 sparkle
        (1174.66, 9.55, 0.070,  0.24),  # D6 firework 2 sparkle
        (1318.51, 10.05, 0.065, 0.00),  # E6
        (1046.50, 13.35, 0.075, 0.00),  # C6 calm closing star
        (1567.98, 13.75, 0.050, 0.16),  # G6 distant sparkle
    ]
    for freq, st, amp, pan in chimes:
        mix += _celesta_chime(freq, st, total_samples, amp=amp, dur=2.5, pan=pan)

    mix = _apply_acoustic_reverb(mix)
    mix -= np.mean(mix, axis=0, keepdims=True)

    in_n = int(0.35 * SAMPLE_RATE)
    out_n = min(int(2.4 * SAMPLE_RATE), total_samples // 2)
    mix[:in_n, :] *= (0.5 * (1.0 - np.cos(np.pi * np.arange(in_n) / in_n)))[:, None]
    mix[-out_n:, :] *= (0.5 * (1.0 + np.cos(np.pi * np.arange(out_n) / out_n)))[:, None]

    peak = float(np.max(np.abs(mix)))
    if peak > 0.0:
        mix = mix * (0.72 / peak)

    pcm = np.clip(mix * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(str(output_path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(pcm.tobytes())

    return output_path


def generate_coder_new_year_music(output_path: Path, duration: float = 21.0) -> Path:
    """Generate a 21.0s 48kHz stereo celebratory score synced with Logo Assemble."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    total_samples = int(round(duration * SAMPLE_RATE))
    mix = np.zeros((total_samples, 2), dtype=np.float64)

    pads = [
        ([130.81, 196.00, 246.94, 329.63], 0.05, 3.2, 0.050),  # Cmaj9 (2026 twilight)
        ([110.00, 164.81, 246.94, 261.63], 2.40, 3.0, 0.055),  # Am9 (midnight scatter)
        ([174.61, 220.00, 261.63, 329.63], 4.80, 3.0, 0.058),  # Fmaj7 (swirl -> 2027)
        ([196.00, 246.94, 293.66, 392.00], 7.00, 2.4, 0.058),  # G6 (2027 lock-in shimmer)
        ([130.81, 196.00, 261.63, 329.63], 8.80, 4.2, 0.060),  # Cmaj7 (Happy New Year + fireworks)
        ([174.61, 220.00, 261.63, 329.63], 12.20, 4.4, 0.056), # Fmaj9 (Fibonacci logo assemble)
        ([130.81, 196.00, 246.94, 329.63], 15.80, 5.2, 0.054), # Cmaj9 (Coder & AccoTax reveal & resolve)
    ]
    for freqs, st, dur, amp in pads:
        mix += _warm_pad_chord(freqs, st, dur, total_samples, amp=amp)

    piano_notes = [
        # Act 1 (0.0 - 1.8s): "2026" shimmers in gently
        (130.81, 0.12, 0.28, -0.20),
        (196.00, 0.52, 0.22, -0.06),
        (246.94, 0.92, 0.21,  0.08),
        (329.63, 1.32, 0.23,  0.16),
        # Act 2 (1.8 - 4.2s): Cosmic scatter burst
        (110.00, 1.85, 0.29, -0.22),
        (164.81, 2.25, 0.23, -0.08),
        (261.63, 2.65, 0.22,  0.08),
        (392.00, 3.05, 0.24,  0.18),
        (329.63, 3.55, 0.22,  0.04),
        (293.66, 3.90, 0.22, -0.06),
        # Act 3 (4.2 - 7.8s): Spiral convergence -> "2027" lock-in
        (87.31,  4.25, 0.28, -0.20),
        (174.61, 4.65, 0.22, -0.06),
        (220.00, 5.05, 0.23,  0.06),
        (329.63, 5.45, 0.24,  0.16),
        (98.00,  5.95, 0.27, -0.18),
        (196.00, 6.35, 0.23, -0.04),
        (293.66, 6.75, 0.24,  0.08),
        (392.00, 7.15, 0.26,  0.18),
        (130.81, 7.50, 0.31, -0.14),
        (523.25, 7.52, 0.22,  0.08),
        # Act 4 (7.8 - 11.4s): "HAPPY NEW YEAR" + fireworks + wishes
        (392.00, 8.10, 0.22, -0.08),
        (523.25, 8.50, 0.25,  0.05),
        (659.25, 8.95, 0.24,  0.15),
        (587.33, 9.45, 0.23,  0.06),
        (523.25, 9.95, 0.24, -0.04),
        (440.00, 10.45, 0.22,  0.04),
        (392.00, 10.95, 0.22, -0.06),
        # Act 5 (11.4 - 18.8s): 8 Fibonacci circles appear & swirl into Coder & AccoTax spiral
        (87.31,  11.50, 0.28, -0.20),  # F2
        (174.61, 11.95, 0.22, -0.08),  # F3
        (261.63, 12.40, 0.22,  0.06),  # C4
        (329.63, 12.85, 0.23,  0.14),  # E4
        (110.00, 13.35, 0.27, -0.18),  # A2 (circles swirl into place)
        (196.00, 13.85, 0.22, -0.04),  # G3
        (293.66, 14.35, 0.23,  0.08),  # D4
        (392.00, 14.85, 0.24,  0.16),  # G4
        (98.00,  15.35, 0.27, -0.16),  # G2
        (246.94, 15.80, 0.23,  0.04),  # B3
        (130.81, 16.25, 0.30, -0.14),  # C3 (logo locks + brand reveal!)
        (261.63, 16.65, 0.23,  0.02),  # C4
        (329.63, 17.05, 0.24,  0.12),  # E4
        (392.00, 17.45, 0.22,  0.16),  # G4
        # Act 6 (18.8 - 21.0s): Warm closing starlight & fade
        (130.81, 18.00, 0.29, -0.12),
        (196.00, 18.40, 0.22,  0.00),
        (329.63, 18.80, 0.22,  0.10),
        (523.25, 19.20, 0.19,  0.00),
    ]
    for freq, st, amp, pan in piano_notes:
        mix += _felt_piano_note(freq, st, total_samples, amp=amp, dur=4.2, pan=pan)

    chimes = [
        (783.99,  2.70, 0.065, -0.25),
        (1046.50, 3.10, 0.060,  0.25),
        (783.99,  6.85, 0.070, -0.20),
        (987.77,  7.15, 0.075,  0.12),
        (1046.50, 7.52, 0.105,  0.00),
        (1318.51, 7.68, 0.085,  0.22),
        (1046.50, 9.00, 0.070, -0.22),
        (1174.66, 9.55, 0.070,  0.24),
        (1318.51, 10.05, 0.065, 0.00),
        # Subtle Fibonacci bead sparkles as circles line up & swirl
        (783.99,  12.15, 0.055, -0.18),
        (880.00,  13.25, 0.058,  0.10),
        (987.77,  14.45, 0.062, -0.12),
        (1046.50, 16.25, 0.095,  0.00),  # Assembled logo arrival chime
        (1318.51, 16.45, 0.075,  0.18),
        (1046.50, 18.85, 0.070,  0.00),
        (1567.98, 19.25, 0.048,  0.14),
    ]
    for freq, st, amp, pan in chimes:
        mix += _celesta_chime(freq, st, total_samples, amp=amp, dur=2.5, pan=pan)

    mix = _apply_acoustic_reverb(mix)
    mix -= np.mean(mix, axis=0, keepdims=True)

    in_n = int(0.35 * SAMPLE_RATE)
    out_n = min(int(2.6 * SAMPLE_RATE), total_samples // 2)
    mix[:in_n, :] *= (0.5 * (1.0 - np.cos(np.pi * np.arange(in_n) / in_n)))[:, None]
    mix[-out_n:, :] *= (0.5 * (1.0 + np.cos(np.pi * np.arange(out_n) / out_n)))[:, None]

    peak = float(np.max(np.abs(mix)))
    if peak > 0.0:
        mix = mix * (0.72 / peak)

    pcm = np.clip(mix * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(str(output_path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(pcm.tobytes())

    return output_path


if __name__ == "__main__":
    out = generate_new_year_music(ROOT_DIR / "media" / "audio" / "happy_new_year_2027.wav", duration=16.0)
    with wave.open(str(out), "rb") as wf:
        frames = wf.getnframes()
        rate = wf.getframerate()
        ch = wf.getnchannels()
        raw = np.frombuffer(wf.readframes(frames), dtype=np.int16).astype(np.float32) / 32767.0
    peak = float(np.max(np.abs(raw)))
    rms = float(np.sqrt(np.mean(raw ** 2)))
    print(f"Generated {out}: {ch}ch @ {rate} Hz, {frames/rate:.2f}s, peak={peak:.4f}, rms={rms:.4f}")
