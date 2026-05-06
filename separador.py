import cv2
from pathlib import Path as _P
import os

def separadorFundoFixo(img_path):
    img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        return None
    
    nome_arquivo = os.path.basename(img_path)
    altura, largura = img.shape

    return img

def separadorFundoMedia(img_path):
    img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        return None
    
    nome_arquivo = os.path.basename(img_path)
    altura, largura = img.shape

    return img

def separadorFundoMediana(img_path):
    img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        return None
    
    nome_arquivo = os.path.basename(img_path)
    altura, largura = img.shape

    return img

ALLOWED_EXTS = {'.jpg', '.jpeg', '.png', '.bmp', '.tif', '.tiff', '.webp', '.avif'}

project_root = _P('.').resolve()
folder_path_fixo = str(project_root / 'ImagensFixo')
folder_path_media = str(project_root / 'ImagensMedia')
folder_path_mediana = str(project_root / 'ImagensMediana')

p_fixo = _P(folder_path_fixo)
p_media = _P(folder_path_media)
p_mediana = _P(folder_path_mediana)

n_images_fixo = sum(1 for item in _P(folder_path_fixo).iterdir() if item.is_file())
n_images_media = sum(1 for item in _P(folder_path_media).iterdir() if item.is_file())
n_images_mediana = sum(1 for item in _P(folder_path_mediana).iterdir() if item.is_file())

# rglob para incluir subpastas; filtra por extensão
files_fixo = sorted([f for f in p_fixo.rglob('*') if f.suffix.lower() in ALLOWED_EXTS])
files_media = sorted([f for f in p_media.rglob('*') if f.suffix.lower() in ALLOWED_EXTS])
files_mediana = sorted([f for f in p_mediana.rglob('*') if f.suffix.lower() in ALLOWED_EXTS])
results_fixo = []
results_media = []
results_mediana = []
names_fixo = []
names_media = []
names_mediana = []

for i, f in enumerate(files_fixo):
    print(f"Processando Círculos da Imagem {i+1}: {f.name}")
    try:
        img = separadorFundoFixo(str(f))
    except Exception as e:
        print(f"Ignorado {f}: {e}")
        continue
    
    if img is None:
        # Se a função não conseguiu ler/processar o arquivo, avisa e pula
        print(f"Falha ao processar {f}")
        continue

    names_fixo.append(f.name)
    results_fixo.append(img)

for i, f in enumerate(files_media):
    print(f"Processando Elipses da Imagem {i+1}: {f.name}")
    try:
        img = separadorFundoMedia(str(f))
    except Exception as e:
        print(f"Ignorado {f}: {e}")
        continue
    
    if img is None:
        # Se a função não conseguiu ler/processar o arquivo, avisa e pula
        print(f"Falha ao processar {f}")
        continue

    names_media.append(f.name)
    results_media.append(img)

for i, f in enumerate(files_mediana):
    print(f"Processando Elipses da Imagem {i+1}: {f.name}")
    try:
        img = separadorFundoMediana(str(f))
    except Exception as e:
        print(f"Ignorado {f}: {e}")
        continue
    
    if img is None:
        # Se a função não conseguiu ler/processar o arquivo, avisa e pula
        print(f"Falha ao processar {f}")
        continue

    names_mediana.append(f.name)
    results_mediana.append(img)


for i in range(len(results_fixo)):
    if results_fixo[i] is not None:
        cv2.imwrite(f"Resultados/fixo_{names_fixo[i]}", results_fixo[i])
        print(f"Resultados da imagem {names_fixo[i]} exportados com sucesso!")

for i in range(len(results_media)):
    if results_media[i] is not None:
        cv2.imwrite(f"Resultados/media_{names_media[i]}", results_media[i])
        print(f"Resultados da imagem {names_media[i]} exportados com sucesso!")

for i in range(len(results_mediana)):
    if results_mediana[i] is not None:
        cv2.imwrite(f"Resultados/mediana_{names_mediana[i]}", results_mediana[i])
        print(f"Resultados da imagem {names_mediana[i]} exportados com sucesso!")