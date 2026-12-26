import subprocess
import json
import os
from pathlib import Path

def processar_lote():
    pasta_atual = Path('.')
    arquivos_mkv = list(pasta_atual.glob('*.mkv'))
    
    if not arquivos_mkv:
        print("Nenhum arquivo .mkv encontrado nesta pasta.")
        return

    print(f"Encontrados {len(arquivos_mkv)} arquivos MKV. Iniciando extração em lote...\n")

    sucessos = 0
    for video_path in arquivos_mkv:
        print(f"Processando: {video_path.name}")
        
        try:
            # 1. Inspecionar as faixas do vídeo
            cmd_probe = [
                'ffprobe', '-v', 'quiet', '-print_format', 'json', '-show_streams', str(video_path)
            ]
            resultado = subprocess.run(cmd_probe, capture_output=True, text=True, check=True)
            dados = json.loads(resultado.stdout)
            
            legendas = []
            for stream in dados.get('streams', []):
                if stream.get('codec_type') == 'subtitle':
                    tags = stream.get('tags', {})
                    legendas.append({
                        'index': stream.get('index'),
                        'idioma': tags.get('language', 'unknown').lower(),
                        'titulo': tags.get('title', '').lower(),
                        'codec': stream.get('codec_name', 'srt')
                    })
            
            if not legendas:
                print("  -> [Aviso] Nenhuma legenda encontrada neste arquivo.\n")
                continue
            
            # 2. Encontrar a melhor faixa em inglês (priorizando diálogo em vez de só placas/músicas)
            faixa_escolhida = None
            for leg in legendas:
                if leg['idioma'] in ['eng', 'en', 'english']:
                    # Tenta evitar faixas focadas apenas em placas/músicas ("signs" ou "songs")
                    if 'sign' not in leg['titulo'] and 'song' not in leg['titulo']:
                        faixa_escolhida = leg
                        break
            
            # Se não achou uma "limpa", pega a primeira em inglês que aparecer
            if not faixa_escolhida:
                for leg in legendas:
                    if leg['idioma'] in ['eng', 'en', 'english']:
                        faixa_escolhideda = leg
                        break
                        
            # Fallback: Se não tiver inglês, pega a primeira legenda disponível
            if not faixa_escolhida:
                faixa_escolhida = legendas[0]

            # 3. Extrair a legenda
            extensao = 'ass' if faixa_escolhida['codec'] in ['ass', 'ssa'] else 'srt'
            saida = video_path.with_suffix(f'.{extensao}')
            
            cmd_extract = [
                'ffmpeg', '-y', '-i', str(video_path), '-map', f"0:{faixa_escolhida['index']}", str(saida)
            ]
            
            subprocess.run(cmd_extract, check=True, capture_output=True)
            print(f"  -> [Sucesso] Salvo como: {saida.name}\n")
            sucessos += 1
            
        except Exception as e:
            print(f"  -> [Erro] Falha ao processar {video_path.name}: {e}\n")

    print(f"Processo em lote concluído! {sucessos} de {len(arquivos_mkv)} arquivos processados com sucesso.")

if __name__ == "__main__":
    processar_lote()
