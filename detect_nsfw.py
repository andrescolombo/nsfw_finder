import opennsfw2 as nsfw
import os
import argparse

image_list_path = '/tmp/image_list.txt'
output_report_path = 'nsfw_report.txt'
all_scores_report_path = 'nsfw_all_scores.txt'

def detect_nsfw_images(image_paths, threshold):
    nsfw_results = []
    all_scores = []

    if image_paths:
        try:
            temp_image_path = '/tmp/temp_nsfw_check.jpg'
            with open(temp_image_path, 'a') as f:
                os.utime(temp_image_path, None)
            nsfw.predict_image(temp_image_path)
            os.remove(temp_image_path)
        except Exception as e:
            print(f"Advertencia: Error al inicializar el modelo (esto puede ser normal si no hay imágenes o si el modelo ya está cargado): {e}")

    for image_path in image_paths:
        if not os.path.exists(image_path):
            print(f"Advertencia: El archivo no existe y será omitido: {image_path}")
            continue
        try:
            score = nsfw.predict_image(image_path)
            all_scores.append(f"{image_path}: Puntuación NSFW: {score:.4f}")
            if score > threshold:
                nsfw_results.append(f"{image_path}: Puntuación NSFW: {score:.4f}")
        except Exception as e:
            print(f"Error procesando {image_path}: {e}")
    return nsfw_results, all_scores

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Detectar imágenes NSFW en una lista de archivos.")
    parser.add_argument('--threshold', type=float, default=0.3, help='Umbral para clasificar una imagen como NSFW (por defecto: 0.3)')
    args = parser.parse_args()

    with open(image_list_path, 'r') as f:
        image_files = [line.strip() for line in f if line.strip()]

    if not image_files:
        print("No se encontraron imágenes para analizar.")
    else:
        print(f"Detectando NSFW en {len(image_files)} imágenes con un umbral de {args.threshold}...")
        nsfw_found, all_scores = detect_nsfw_images(image_files, args.threshold)

        with open(output_report_path, 'w') as f:
            if nsfw_found:
                f.write("Imágenes NSFW detectadas:\n")
                for res in nsfw_found:
                    f.write(res + '\n')
            else:
                f.write("No se detectaron imágenes NSFW con el umbral actual.\n")
        print(f"Reporte de NSFW guardado en {output_report_path}")

        with open(all_scores_report_path, 'w') as f:
            f.write("Todas las puntuaciones NSFW:\n")
            for score_entry in all_scores:
                f.write(score_entry + '\n')
        print(f"Reporte de todas las puntuaciones guardado en {all_scores_report_path}")

