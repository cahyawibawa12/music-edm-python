from midiutil import MIDIFile
import random

# =========================================
# CREATE MIDI
# =========================================

midi = MIDIFile(6)

tempo = 95

for t in range(6):
    midi.addTempo(t, 0, tempo)

# =========================================
# TRACKS
# =========================================

LEAD = 0
BELL = 1
BASS = 2
PAD = 3
STRINGS = 4
DRUM = 5

drum_channel = 9

# =========================================
# INSTRUMENTS
# =========================================

# Synth Lead
midi.addProgramChange(LEAD, 0, 0, 81)

# Bell
midi.addProgramChange(BELL, 1, 0, 15)

# Bass Synth
midi.addProgramChange(BASS, 2, 0, 39)

# Warm Pad
midi.addProgramChange(PAD, 3, 0, 89)

# Strings
midi.addProgramChange(STRINGS, 4, 0, 49)

# =========================================
# CHORDS
# =========================================

# Am - F - C - G
chords = [
    [57, 60, 64],
    [53, 57, 60],
    [48, 52, 55],
    [55, 59, 62]
]

bassline = [33, 29, 24, 31]

# =========================================
# MAIN LEAD MELODY
# =========================================

lead_melody = [
    76, 74, 72, 69,
    72, 74, 76, 81,

    79, 76, 74, 72,
    69, 72, 74, 76
]

# =========================================
# BELL MELODY
# =========================================

bell_melody = [
    88, 86, 84, 81,
    84, 86, 88, 91
]

# =========================================
# INTRO
# =========================================

for bar in range(0, 16, 4):

    idx = (bar // 4) % 4
    chord = chords[idx]

    # Soft pad
    for note in chord:
        midi.addNote(
            PAD,
            3,
            note + 12,
            bar,
            4,
            45
        )

    # Strings
    for note in chord:
        midi.addNote(
            STRINGS,
            4,
            note,
            bar,
            4,
            35
        )

# =========================================
# BUILD UP
# =========================================

time = 16

for note in lead_melody:

    midi.addNote(
        LEAD,
        0,
        note,
        time,
        1,
        80
    )

    time += 1

# Snare build
snare_time = 24

for i in range(16):

    midi.addNote(
        DRUM,
        drum_channel,
        38,
        snare_time,
        0.2,
        60 + i * 3
    )

    snare_time += 0.25

# =========================================
# DROP 1
# =========================================

time = 32

for section in range(8):

    idx = section % 4

    chord = chords[idx]

    # PAD
    for note in chord:
        midi.addNote(
            PAD,
            3,
            note + 12,
            time,
            4,
            85
        )

    # STRINGS
    for note in chord:
        midi.addNote(
            STRINGS,
            4,
            note + 24,
            time,
            4,
            65
        )

    # BASS
    midi.addNote(
        BASS,
        2,
        bassline[idx],
        time,
        4,
        120
    )

    # KICK
    for beat in range(4):
        midi.addNote(
            DRUM,
            drum_channel,
            36,
            time + beat,
            0.25,
            127
        )

    # CLAP
    midi.addNote(
        DRUM,
        drum_channel,
        39,
        time + 1,
        0.25,
        100
    )

    midi.addNote(
        DRUM,
        drum_channel,
        39,
        time + 3,
        0.25,
        100
    )

    # HIHAT
    for h in range(8):
        midi.addNote(
            DRUM,
            drum_channel,
            42,
            time + h * 0.5,
            0.15,
            75
        )

    # LEAD
    lead_time = time

    for note in lead_melody:

        midi.addNote(
            LEAD,
            0,
            note + 12,
            lead_time,
            0.5,
            110
        )

        lead_time += 0.5

    # BELL
    bell_time = time

    for note in bell_melody:

        midi.addNote(
            BELL,
            1,
            note,
            bell_time,
            0.5,
            80
        )

        bell_time += 0.5

    time += 4

# =========================================
# BREAKDOWN
# =========================================

for bar in range(64, 80, 4):

    idx = (bar // 4) % 4
    chord = chords[idx]

    # Ambient pad
    for note in chord:
        midi.addNote(
            PAD,
            3,
            note + 12,
            bar,
            4,
            40
        )

    # Bell ambience
    midi.addNote(
        BELL,
        1,
        random.choice([84, 86, 88]),
        bar,
        2,
        55
    )

# =========================================
# FINAL DROP
# =========================================

time = 80

for section in range(8):

    idx = section % 4

    chord = chords[idx]

    # PAD
    for note in chord:
        midi.addNote(
            PAD,
            3,
            note + 12,
            time,
            4,
            95
        )

    # STRINGS
    for note in chord:
        midi.addNote(
            STRINGS,
            4,
            note + 24,
            time,
            4,
            75
        )

    # BASS
    midi.addNote(
        BASS,
        2,
        bassline[idx],
        time,
        4,
        127
    )

    # DRUMS
    for beat in range(4):

        midi.addNote(
            DRUM,
            drum_channel,
            36,
            time + beat,
            0.25,
            127
        )

    midi.addNote(
        DRUM,
        drum_channel,
        39,
        time + 1,
        0.25,
        120
    )

    midi.addNote(
        DRUM,
        drum_channel,
        39,
        time + 3,
        0.25,
        120
    )

    # HIHAT
    for h in range(8):

        midi.addNote(
            DRUM,
            drum_channel,
            42,
            time + h * 0.5,
            0.15,
            85
        )

    # LEAD
    lead_time = time

    for note in lead_melody:

        midi.addNote(
            LEAD,
            0,
            note + 24,
            lead_time,
            0.5,
            120
        )

        lead_time += 0.5

    # BELL
    bell_time = time

    for note in bell_melody:

        midi.addNote(
            BELL,
            1,
            note + 12,
            bell_time,
            0.5,
            90
        )

        bell_time += 0.5

    time += 4

# =========================================
# SAVE MIDI
# =========================================

with open("cinematic_edm.mid", "wb") as output_file:
    midi.writeFile(output_file)

print("Cinematic EDM berhasil dibuat 🔥")
print("File: cinematic_edm.mid")