"""Generate timed English voiceover WAV clips for the BST deletion tutorial."""

from pathlib import Path
import subprocess
import wave

VOICEOVER_SEGMENTS: list[tuple[str, str]] = [
    (
        "seg_01_intro",
        "Welcome to Coder and AccoTax. Today we will learn how to delete a node from a "
        "Binary Search Tree when that node has two children, and those children also have "
        "their own subtrees.",
    ),
    (
        "seg_02_target",
        "Suppose we want to delete node 50. Notice that 50 has a left subtree rooted at 30 "
        "and a right subtree rooted at 70, each with children and grandchildren. We cannot "
        "simply remove 50, because every value on the left must stay smaller than the root, "
        "and every value on the right must stay larger.",
    ),
    (
        "seg_03_rule",
        "Here is the deletion rule for two children: replace the node with its Inorder "
        "Successor, the smallest value in its right subtree. To find it, step right once "
        "to 70, then move as far left as possible until reaching 60.",
    ),
    (
        "seg_04_child65",
        "Notice that 60 has no left child, making it the smallest value greater than 50. "
        "However, 60 still has a right child, 65, which we must keep attached to the tree.",
    ),
    (
        "seg_05_copy",
        "First, copy the successor value, 60, into the target node. Because 60 is greater "
        "than everything in the left subtree and smaller than everything else on the right, "
        "the Binary Search Tree property holds.",
    ),
    (
        "seg_06_relink",
        "Next, delete the old node 60, and promote its right child 65 up to become the "
        "new left child of 70.",
    ),
    (
        "seg_07_verify",
        "Finally, check the inorder traversal: 10, 20, 25, 30, 35, 40, 60, 65, 70, 80, "
        "and 90. Every value is strictly sorted, confirming the Binary Search Tree is valid. "
        "Thanks for watching!",
    ),
]


def get_wav_duration(wav_path: Path) -> float:
    """Return exact duration of a WAV file in seconds."""
    with wave.open(str(wav_path), "rb") as wf:
        return wf.getnframes() / float(wf.getframerate())


def load_existing_clips(out_dir: Path) -> list[tuple[str, Path, float, str]] | None:
    """Load pre-generated WAV clips (e.g., from AI Awaaz) if all segments exist."""
    clips: list[tuple[str, Path, float, str]] = []
    for seg_id, text in VOICEOVER_SEGMENTS:
        wav_path = out_dir / f"{seg_id}.wav"
        if not wav_path.exists():
            return None
        clips.append((seg_id, wav_path, get_wav_duration(wav_path), text))
    return clips


def generate_voiceover_clips(
    out_dir: Path,
    voice_name: str = "Microsoft David Desktop",
    rate: int = -1,
) -> list[tuple[str, Path, float, str]]:
    """Synthesize all voiceover WAV clips using Windows SpeechSynthesizer.

    Returns:
        List of ``(segment_id, wav_path, duration_seconds, text)``.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    ps_lines = [
        "Add-Type -AssemblyName System.Speech",
        "$synth = New-Object System.Speech.Synthesis.SpeechSynthesizer",
        f"$synth.SelectVoice('{voice_name}')",
        f"$synth.Rate = {rate}",
        "$synth.Volume = 100",
    ]

    results: list[tuple[str, Path, float, str]] = []
    paths_to_measure: list[tuple[str, Path, str]] = []
    for seg_id, text in VOICEOVER_SEGMENTS:
        wav_path = out_dir / f"{seg_id}.wav"
        escaped_text = text.replace("'", "''")
        escaped_path = str(wav_path).replace("'", "''")
        ps_lines.append(f"$synth.SetOutputToWaveFile('{escaped_path}')")
        ps_lines.append(f"$synth.Speak('{escaped_text}')")
        paths_to_measure.append((seg_id, wav_path, text))

    ps_lines.append("$synth.SetOutputToNull()")
    ps_lines.append("$synth.Dispose()")

    subprocess.run(
        ["powershell", "-NoProfile", "-Command", "; ".join(ps_lines)],
        check=True,
    )

    for seg_id, wav_path, text in paths_to_measure:
        results.append((seg_id, wav_path, get_wav_duration(wav_path), text))

    return results


if __name__ == "__main__":
    clips = generate_voiceover_clips(Path("media/audio/bst_voiceover"))
    total = 0.0
    for seg_id, path, dur, _ in clips:
        print(f"{seg_id}: {dur:.2f}s -> {path}")
        total += dur
    print(f"Total speech duration: {total:.2f}s")
