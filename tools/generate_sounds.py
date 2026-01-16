import wave
import math
import struct
import os
import random

# Create directory
ASSETS_DIR = "assets/sounds"
os.makedirs(ASSETS_DIR, exist_ok=True)

def generate_wave(filename, duration, freq_func, volume=0.3, wave_type='sine'):
    sample_rate = 44100
    n_samples = int(sample_rate * duration)
    
    path = os.path.join(ASSETS_DIR, filename)
    
    with wave.open(path, 'w') as w:
        w.setnchannels(1) # Mono
        w.setsampwidth(2) # 16-bit
        w.setframerate(sample_rate)
        
        for i in range(n_samples):
            t = float(i) / sample_rate
            freq = freq_func(t, duration)
            
            # Base phase
            phase = 2 * math.pi * freq * t
            
            if wave_type == 'square':
                val = 1.0 if math.sin(phase) > 0 else -1.0
            elif wave_type == 'saw':
                val = 2.0 * (phase / (2 * math.pi) - math.floor(0.5 + phase / (2 * math.pi)))
            else: # Sine (Smoothest)
                val = math.sin(phase)
                
            # Apply Envelope (Fade in/out) to avoid clicks
            envelope = 1.0
            if t < 0.05: envelope = t / 0.05
            if t > duration - 0.05: envelope = (duration - t) / 0.05
            
            final_val = val * volume * envelope
            
            data = struct.pack('<h', int(final_val * 32767.0))
            w.writeframes(data)
            
    print(f"Generated {filename}")

# 1. JUMP: Soft rising woop
def jump_freq(t, d):
    return 300 + (t/d) * 200

# 2. COLLECT: Pleasant high ding (Coin style)
def collect_freq(t, d):
    # Two tones
    if t < d * 0.5: return 1200
    return 1600

# 3. DIE: Low descent
def die_freq(t, d):
    return 200 - (t/d) * 150

if __name__ == "__main__":
    # Generate softer sounds using sine waves
    generate_wave("jump.wav", 0.15, jump_freq, volume=0.25, wave_type='sine')
    generate_wave("pickup.wav", 0.2, collect_freq, volume=0.2, wave_type='sine')
    generate_wave("die.wav", 0.4, die_freq, volume=0.3, wave_type='saw') # Sawtooth for a bit of grit but low pitch
    
    print("Smoother sound generation complete.")