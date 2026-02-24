import librosa
import numpy as np

def genera_svg_waveform(file_audio, file_output, n_barre=20000):
    # 1. Caricamento audio
    # y: dati ampiezza, sr: frequenza di campionamento
    y, sr = librosa.load(file_audio)

    # 2. Elaborazione dati
    # Dividiamo l'audio in blocchi per calcolare i picchi di volume
    campioni_per_barra = len(y) // n_barre
    altezze = []
    
    for i in range(n_barre):
        inizio = i * campioni_per_barra
        fine = (i + 1) * campioni_per_barra
        fetta = y[inizio:fine]
        
        if len(fetta) > 0:
            # Calcoliamo il picco massimo di volume in questo intervallo
            volume = np.max(np.abs(fetta))
            altezze.append(volume)
    
    # Normalizziamo le altezze su una scala da 0 a 100 per l'SVG
    max_vol = max(altezze) if altezze else 1
    altezze_normalizzate = [(h / max_vol) * 100 for h in altezze]

    # 3. Costruzione della stringa SVG
    spessore_barra = 10  # Larghezza di ogni sezione
    larghezza_totale = n_barre * spessore_barra
    altezza_canvas = 120
    centro_y = altezza_canvas / 2

    # Intestazione del file SVG
    svg_header = f'<svg viewBox="0 0 {larghezza_totale} {altezza_canvas}" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none">\n'
    svg_content = ""

    for i, h in enumerate(altezze_normalizzate):
        # x e width coincidono (spessore_barra) per eliminare lo spazio vuoto
        x = i * spessore_barra
        y_pos = centro_y - (h / 2)
        
        # width="{spessore_barra}" assicura che non ci siano gap
        svg_content += f'  <rect x="{x}" y="{y_pos}" width="{spessore_barra}" height="{h}" fill="#4285F4" />\n'

    svg_footer = "</svg>"

    # 4. Scrittura del file finale
    with open(file_output, "w") as f:
        f.write(svg_header + svg_content + svg_footer)

    print(f"✅ Waveform generata con successo in: {file_output}")

# --- ESECUZIONE ---
if __name__ == "__main__":
    try:
        nome_file_audio = "audio.wav" # Assicurati che il file esista nella cartella
        risoluzione = int(input("Inserisci il numero di barre (es. 20000): "))
        
        genera_svg_waveform(nome_file_audio, "waveform_continua.svg", n_barre=risoluzione)
    except FileNotFoundError:
        print("Errore: Il file 'audio.wav' non è stato trovato.")
    except Exception as e:
        print(f"Si è verificato un errore: {e}")
