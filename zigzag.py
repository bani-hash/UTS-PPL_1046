import time, sys, random

indent = 0
indentIncreasing = True

# Bounce untuk mood & evolution
bounce_count = 0
total_bounce = 0

# Mood awal
mood = "calm"
mood_timer = 0  # untuk menentukan kapan mood berubah

# Evolusi awal
level = 1

# Bentuk dasar berdasarkan mood
base_shapes = {
    "calm":   "********",
    "angry":  "//////\\\\",
    "hyper":  "><><><><",
    "sleepy": "zzzzzzzz"
}

# Dialog berdasarkan mood
dialogues = {
    "calm":   ["aku tenang~", "anginnya sejuk", "hmm...", "diam itu damai"],
    "angry":  ["RAWR!", "grrr!", "jangan ganggu!", "aku marah!"],
    "hyper":  ["WOOHOO!!", "LET'S GO!!", "aku terlalu semangat!", "gasken!"],
    "sleepy": ["ngantuk...", "zzz...", "5 menit lagi...", "biarkan aku tidur..."]
}

# Evolusi bentuk tambahan
level_shapes = {
    1: lambda shape: shape,
    2: lambda shape: "[" + shape + "]",
    3: lambda shape: "<" + shape + ">",
}

# Variabel gerakan vertikal
vertical_offset = 0
jump_direction = 1


def choose_new_mood(current):
    moods = ["calm", "angry", "hyper", "sleepy"]
    moods.remove(current)
    return random.choice(moods)


try:
    while True:
        # ===========================
        # Mood berubah secara periodik
        # ===========================
        mood_timer += 1
        if mood_timer >= random.randint(25, 50):
            mood = choose_new_mood(mood)
            mood_timer = 0

        # ===========================
        # Mutasi bentuk sesuai mood
        # ===========================
        base_shape = base_shapes[mood]

        # ===========================
        # Evolusi berdasarkan total bounce
        # ===========================
        if total_bounce >= 50:
            level = 3
        elif total_bounce >= 20:
            level = 2

        shape = level_shapes[level](base_shape)

        # ===========================
        # Kecepatan & gerakan horizontal
        # ===========================
        if mood == "calm":
            speed = 0.1
            indent_step = 1
        elif mood == "angry":
            speed = 0.05
            indent_step = 2
        elif mood == "sleepy":
            speed = 0.2
            indent_step = 1
        elif mood == "hyper":
            speed = 0.03
            indent_step = random.randint(1, 4)

        # ===========================
        # Gerakan vertikal (melompat)
        # ===========================
        if mood == "hyper":
            vertical_offset += jump_direction
            if vertical_offset > 2 or vertical_offset < 0:
                jump_direction *= -1
        else:
            vertical_offset = 0  # tidak melompat saat bukan hyper

        # ===========================
        # Cetak makhluk ASCII
        # ===========================
        print("\n" * vertical_offset + " " * indent + shape + f"  (Lv{level}, {mood})")

        # ===========================
        # 10% kemungkinan makhluk bicara
        # ===========================
        if random.random() < 0.10:
            print(" " * indent + "  \"" + random.choice(dialogues[mood]) + "\"")

        # Delay
        time.sleep(speed)

        # ===========================
        # Logika bounce horizontal
        # ===========================
        if indentIncreasing:
            indent += indent_step
            if indent >= 20:
                indentIncreasing = False
                bounce_count += 1
                total_bounce += 1
        else:
            indent -= indent_step
            if indent <= 0:
                indentIncreasing = True
                bounce_count += 1
                total_bounce += 1

        # Mood berubah setelah bounce tertentu
        if bounce_count >= 5:
            bounce_count = 0
            mood = choose_new_mood(mood)
            mood_timer = 0

except KeyboardInterrupt:
    print("\nASCII lifeform terminated.")
    sys.exit()
