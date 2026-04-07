from moviepy import VideoFileClip, concatenate_videoclips
import pathlib
import os

def concatenator(input_dir, input_duration):
    dir_principal = pathlib.Path(input_dir)
    input_duration = float(input_duration)

    for folder in dir_principal.iterdir():
        if not folder.is_dir():
            continue

        valid_videos = []
        print(f"\n--- Analizando carpeta: {folder.name} ---")

        # Filtrado de archivos
        video_items = sorted([
            f for f in folder.iterdir() 
            if f.suffix.lower() in ['.mp4', '.avi', '.mov']
        ])

        for video_path in video_items:
            try:
                # Cargamos el clip (sin audio momentáneamente)
                with VideoFileClip(str(video_path)) as video:
                    if video.duration <= input_duration:
                        # Si es válido, lo cargamos completo 
                        clip = VideoFileClip(str(video_path))
                        valid_videos.append(clip)
                        print(f"  [AÑADIDO] {video_path.name} ({video.duration}s)")
                    else:
                        print(f"  [SALTADO] {video_path.name} (Excede duración)")
            except Exception as e:
                print(f"  [ERROR] No se pudo leer {video_path.name}: {e}")

        # Concatenación eficiente
        if valid_videos:
            output_file = dir_principal / f"{folder.name}_completed.mp4"
            print(f"\n>> Exportando: {output_file.name}...")
            
            try:
                final_clip = concatenate_videoclips(valid_videos, method="compose")
       
                final_clip.write_videofile(
                    str(output_file),
                    codec="libx264",
                    audio_codec="aac",
                    temp_audiofile='temp-audio.m4a',
                    remove_temp=True,
                    threads=os.cpu_count(),
                )
            finally:
                # Limpieza de memoria
                final_clip.close()
                for v in valid_videos:
                    v.close()
                print(f"✓ Proceso finalizado para {folder.name}")
        else:
            print(f"No hay videos que cumplan los requisitos en {folder.name}")