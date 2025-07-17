import pandas as pd
import geopy.distance
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter
from geopy.point import Point
from geopy.distance import distance
from tqdm import tqdm
import time
import numpy as np
import os

# ==============================================================================
# CONFIGURAÇÕES GERAIS
# ==============================================================================

# Quantidade de cidades próximas que você deseja encontrar por cidade de origem
N_RESULTADOS = 5

# Raio inicial da busca em km. Se não encontrar o suficiente, o sistema expandirá.
RAIO_INICIAL = 15  # km

# Quantidade de direções ao redor da cidade que serão usadas para a busca.
# Isso determina em quantos "pontos" ao redor da origem a busca será feita.
#
# Quanto maior o número, mais pontos são avaliados, resultando em:
# - Maior precisão na identificação das cidades vizinhas,
# - Melhor cobertura do entorno,
# - Porém, aumenta o tempo total da busca, pois cada ponto faz uma requisição.
#
# Exemplos:
# - ANGULOS_BUSCA = 16  => busca a cada 22,5° (360° / 16), menos pontos, menos preciso, mais rápido.
# - ANGULOS_BUSCA = 36  => busca a cada 10°, equilíbrio entre precisão e velocidade.
# - ANGULOS_BUSCA = 72  => busca a cada 5°, mais pontos, mais preciso, porém mais lento.
#
# Recomendo iniciar com 36 e ajustar conforme a necessidade de precisão e tempo disponível.
ANGULOS_BUSCA = 72

# Raio máximo permitido. Evita loops infinitos caso haja erro ou cidade isolada.
# Pode definir como None se quiser continuar indefinidamente até encontrar.
RAIO_MAXIMO = 120   # km (ajuste conforme necessidade)

# ============================================================================== 
# CIDADES A PROCESSAR
# ==============================================================================

# Lista de cidades para as quais você quer encontrar vizinhas próximas.
# Essas cidades precisam ter coordenadas conhecidas (latitude/longitude)
df_cidades = pd.DataFrame({ 
    'nome': ['São Paulo', 'Rio de Janeiro'], 
    'estado': ['SP', 'RJ'], 
    'latitude': [-23.55052, -22.906847], 
    'longitude': [-46.633308, -43.172896] 
})


# ==============================================================================
# FUNÇÃO DE BUSCA
# ==============================================================================

def encontrar_cidades_proximas_auto(cidade_origem_nome_completo, coord_origem, id_cidade_origem):
    print(f"\n🔍 Buscando cidades próximas de '{cidade_origem_nome_completo}'...")
    inicio = time.time()

    # Configura o geolocator com user_agent personalizado (melhor para uso responsável)
    geolocator = Nominatim(user_agent="cidades_proximas")

    # RateLimiter com min_delay de 1s para respeitar limite da API,
    # max_retries para tentar até 3 vezes em falhas, espera 3s entre tentativas
    geocode = RateLimiter(
        geolocator.geocode,
        min_delay_seconds=1,
        max_retries=3,
        error_wait_seconds=3.0,
        swallow_exceptions=False
    )
    reverse = RateLimiter(
        geolocator.reverse,
        min_delay_seconds=1,
        max_retries=3,
        error_wait_seconds=3.0,
        swallow_exceptions=False
    )

    nome_cidade_origem = cidade_origem_nome_completo.split(',')[0].strip().lower()
    cidades_encontradas = set()
    raio_atual = RAIO_INICIAL

    while raio_atual <= RAIO_MAXIMO:
        pontos = []
        for angulo in np.linspace(0, 360, ANGULOS_BUSCA, endpoint=False):
            for r in np.linspace(raio_atual / 5, raio_atual, 5):
                pontos.append((r, angulo))

        print(f"📡 Buscando em raio de até {raio_atual} km com {len(pontos)} pontos...")
        for r, angulo in tqdm(pontos, desc=f"🌐 {cidade_origem_nome_completo} ({raio_atual} km)", ncols=90):
            try:
                ponto = distance(kilometers=r).destination(Point(*coord_origem), bearing=angulo)

                # Aumenta timeout para 10 segundos para reduzir erro de timeout
                location = reverse(ponto, language='pt', exactly_one=True, timeout=10)

                if location and hasattr(location, 'raw'):
                    # Para analisar todas as informações retornadas, descomente a linha abaixo
                    # print(location.raw)

                    addr = location.raw.get('address', {})
                    nome_cidade = (
                        addr.get('city') or addr.get('town') or addr.get('village') or
                        addr.get('municipality') or addr.get('hamlet')
                    )
                    estado = addr.get('state')

                    if nome_cidade and estado and nome_cidade.lower() != nome_cidade_origem:
                        cidades_encontradas.add(f"{nome_cidade}, {estado}")
            except geopy.exc.GeocoderUnavailable as e:
                print(f"⏱️ Timeout ou indisponibilidade da API: {e}")
                continue
            except Exception as e:
                print(f"⚠️ Erro inesperado ao buscar ponto: {e}")
                continue

        if len(cidades_encontradas) >= N_RESULTADOS:
            break
        raio_atual += RAIO_INICIAL

    if not cidades_encontradas:
        print("⚠️ Nenhuma cidade próxima foi encontrada.")
        return None

    # Geocodifica e calcula distância para todas as cidades encontradas
    lista_cidades = []
    for nome_cidade_completo in cidades_encontradas:
        try:
            location_candidata = geocode(nome_cidade_completo, timeout=10)
            if location_candidata:
                coord_cand = (location_candidata.latitude, location_candidata.longitude)
                distancia_km = geopy.distance.distance(coord_origem, coord_cand).km

                cidade, estado = nome_cidade_completo.split(',')
                lista_cidades.append({
                    'id_cidade_origem': id_cidade_origem,
                    'cidade_origem': nome_cidade_origem.title(),
                    'estado_origem': cidade_origem_nome_completo.split(',')[1].strip(),
                    'latitude_origem': coord_origem[0],
                    'longitude_origem': coord_origem[1],
                    'cidade_proxima': cidade.strip(),
                    'estado_proxima': estado.strip(),
                    'distancia_km': distancia_km,
                    'latitude': location_candidata.latitude,
                    'longitude': location_candidata.longitude
                })
        except geopy.exc.GeocoderUnavailable as e:
            print(f"⏱️ Timeout ou indisponibilidade da API na geocodificação: {e}")
            continue
        except Exception as e:
            print(f"⚠️ Erro inesperado na geocodificação: {e}")
            continue

    if not lista_cidades:
        print("⚠️ Não foi possível obter coordenadas válidas.")
        return None

    fim = time.time()
    duracao_minutos = round((fim - inicio) / 60, 2)
    print(f"✅ Busca finalizada em {duracao_minutos} minutos.")

    df_proximas = pd.DataFrame(lista_cidades)
    df_proximas = df_proximas.sort_values(by='distancia_km').reset_index(drop=True)
    return df_proximas.head(N_RESULTADOS)

# ==============================================================================
# EXECUÇÃO DO SCRIPT
# ==============================================================================

if __name__ == '__main__':
    resultados_gerais = []
    for index, linha in df_cidades.iterrows():
        cidade_para_buscar_nome = f"{linha['nome']}, {linha['estado']}"
        coord_origem = (linha['latitude'], linha['longitude'])
        df_resultado = encontrar_cidades_proximas_auto(cidade_para_buscar_nome, coord_origem, index)

        if df_resultado is not None:
            resultados_gerais.append(df_resultado)
            print("\n----------------------------------------------------")
            print(f"| Cidades mais próximas de: {cidade_para_buscar_nome}")
            print("----------------------------------------------------")
            print(df_resultado[['cidade_proxima', 'estado_proxima', 'distancia_km']].round(2))
            print("====================================================\n")
        else:
            print(f"❌ Nenhuma cidade encontrada para {cidade_para_buscar_nome}\n")

    if resultados_gerais:
        df_resultado_final = pd.concat(resultados_gerais, ignore_index=True).reset_index(drop=True)
        df_resultado_final.insert(0, 'id', df_resultado_final.index)
        colunas_ordenadas = [
            'id', 'id_cidade_origem', 'cidade_origem', 'estado_origem', 'latitude_origem', 'longitude_origem',
            'cidade_proxima', 'estado_proxima', 'distancia_km', 'latitude', 'longitude'
        ]
        df_resultado_final = df_resultado_final[colunas_ordenadas]

        print("\n📄 Resultado final consolidado:")
        print(df_resultado_final.round(2))

        os.makedirs("resultado_cidades", exist_ok=True)
        df_resultado_final.to_csv("resultado_cidades/cidades_proximas.csv", index=False, sep=';', encoding='utf-8-sig')
        print("\n✅ Arquivo 'resultado_cidades/cidades_proximas.csv' gerado com sucesso!")
