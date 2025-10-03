# 🗺️ Buscador de Cidades Próximas

> **Quando a simplicidade resolve problemas complexos do mundo real**

## 💡 O Problema que Este Sistema Resolve

### A Motivação por Trás da Solução

Você já se deparou com APIs de meteorologia, consulta de dados regionais ou serviços de geolocalização que simplesmente **não possuem informações da sua cidade**? 

Este foi o problema real que inspirou este projeto. Muitas APIs públicas - especialmente de meteorologia, qualidade do ar e dados ambientais - têm **cobertura incompleta** de municípios, principalmente em regiões menos populosas ou cidades menores. 

**A solução?** Um sistema inteligente que **automaticamente encontra a cidade mais próxima com dados disponíveis**, garantindo que você sempre tenha informações relevantes, mesmo quando sua localização exata não está coberta pela API.

### Por Que Isso Importa?

Em aplicações reais - desde dashboards meteorológicos até sistemas de logística - **a ausência de dados não pode ser uma opção**. Este sistema:

✅ **Elimina falhas de dados** substituindo cidades sem cobertura por vizinhas próximas  
✅ **Mantém a precisão** ao buscar alternativas dentro de raios controlados  
✅ **Automatiza decisões** que antes exigiriam intervenção manual  
✅ **Escala facilmente** para processar múltiplas localidades simultaneamente

---

## 🎯 Por Que Este Projeto se Destaca?

### 1. **Resolução Criativa de Problemas Reais** 🧠
Não é apenas código - é uma **solução inteligente para uma lacuna comum em integrações de APIs**. Demonstra capacidade de:
- Identificar problemas práticos em sistemas de produção
- Criar workarounds elegantes e automatizados
- Pensar além das limitações de terceiros

### 2. **Arquitetura Bem Planejada** 🏗️
```
Problema → Análise → Algoritmo Inteligente → Expansão Progressiva → Validação → Output Estruturado
```
- **Busca radial progressiva** com expansão automática de raio
- **Rate limiting** implementado para uso responsável de APIs públicas
- **Tratamento robusto de exceções** (timeouts, indisponibilidades, dados faltantes)
- **Configurações modulares** permitindo ajuste fino entre precisão e performance

### 3. **Código Limpo e Profissional** 📝
- Documentação clara e abrangente
- Variáveis e constantes bem nomeadas
- Separação lógica de responsabilidades
- Uso de bibliotecas consolidadas (`geopy`, `pandas`, `tqdm`)
- Feedback visual durante execução (progress bars, emojis informativos)

### 4. **Escalabilidade e Flexibilidade** ⚙️
O sistema permite configurar:
- **Precisão da busca** (quantidade de pontos ao redor da origem)
- **Raio de cobertura** (inicial e máximo)
- **Número de resultados** desejados
- **Timeout e retries** para resiliência

### 5. **Saída Estruturada e Reutilizável** 📊
Gera CSV padronizado com:
- IDs únicos para rastreamento
- Coordenadas geográficas completas
- Distâncias calculadas com precisão
- Relacionamento origem-destino preservado

---

## 🌟 Características Técnicas

- **🎯 Geolocalização Precisa**: Utiliza a vasta base de dados do OpenStreetMap via Nominatim
- **🔍 Busca Inteligente**: Realiza buscas em múltiplos pontos com raio de expansão progressivo e automática
- **⚡ Controle de Requisições**: Implementa `RateLimiter` para uso responsável da API pública
- **⚙️ Altamente Configurável**: Ajuste parâmetros como número de resultados, raio de busca e densidade dos pontos
- **📊 Saída Estruturada**: Gera arquivo CSV consolidado com distâncias e coordenadas geográficas
- **🛡️ Tratamento de Erros**: Manejo robusto de timeouts, falhas da API e dados inconsistentes
- **🔄 Busca Adaptativa**: Expande automaticamente o raio até encontrar a quantidade desejada de cidades
- **📈 Feedback em Tempo Real**: Barra de progresso e logs informativos durante a execução

---

## 🎯 Casos de Uso Práticos

### **Aplicações em Produção**
- **APIs de Meteorologia**: Obter dados de cidades vizinhas quando a localização exata não tem cobertura
- **Sistemas de Qualidade do Ar**: Buscar estações de monitoramento próximas
- **Dashboards Regionais**: Preencher lacunas de dados automaticamente

### **Análise e Planejamento**
- **Análise Espacial**: Identificação de clusters urbanos e regiões metropolitanas
- **Planejamento Logístico**: Otimização de rotas de distribuição e centros de entrega
- **Estudos Regionais**: Análise de desenvolvimento urbano e expansão territorial
- **Planejamento de Negócios**: Identificação de mercados potenciais e áreas de cobertura

## 🚀 Instalação

### Pré-requisitos

- Python 3.7 ou superior
- Conexão com a internet

### Dependências

```bash
pip install pandas geopy tqdm numpy
```

Ou instale usando o arquivo de requirements:

```bash
pip install -r requirements.txt
```

## 📖 Como Usar

### Configuração Básica

1. **Clone o repositório**:
```bash
git clone https://github.com/seu-usuario/cidades-proximas.git
cd cidades-proximas
```

2. **Configure as cidades de origem** no arquivo `Cidades proximas.py`:
```python
df_cidades = pd.DataFrame({ 
    'nome': ['São Paulo', 'Rio de Janeiro'], 
    'estado': ['SP', 'RJ'], 
    'latitude': [-23.55052, -22.906847], 
    'longitude': [-46.633308, -43.172896] 
})
```

3. **Execute o script**:
```bash
python "Cidades proximas.py"
```

### Parâmetros Configuráveis

| Parâmetro | Descrição | Valor Padrão |
|-----------|-----------|--------------|
| `N_RESULTADOS` | Número de cidades próximas por origem | 5 |
| `RAIO_INICIAL` | Raio inicial de busca (km) | 15 |
| `ANGULOS_BUSCA` | Pontos de busca ao redor da origem | 72 |
| `RAIO_MAXIMO` | Raio máximo permitido (km) | 120 |

#### Configuração de Precisão vs Velocidade

```python
# Busca rápida (menos precisa)
ANGULOS_BUSCA = 16  # busca a cada 22,5°

# Busca equilibrada (recomendada)
ANGULOS_BUSCA = 36  # busca a cada 10°

# Busca precisa (mais lenta)
ANGULOS_BUSCA = 72  # busca a cada 5°
```

## 📊 Exemplo de Saída

O script gera um arquivo CSV (`resultado_cidades/cidades_proximas.csv`) com a seguinte estrutura:

```
id,id_cidade_origem,cidade_origem,estado_origem,latitude_origem,longitude_origem,cidade_proxima,estado_proxima,distancia_km,latitude,longitude
0,0,São Paulo,SP,-23.55052,-46.633308,Osasco,SP,12.45,-23.532,-46.7916
1,0,São Paulo,SP,-23.55052,-46.633308,Guarulhos,SP,15.82,-23.4629,-46.5333
```

### Exemplo de Execução

```bash
🔍 Buscando cidades próximas de 'São Paulo, SP'...
📡 Buscando em raio de até 15 km com 40 pontos...
🌐 São Paulo, SP (15 km): 100%|████████████| 40/40 [00:39<00:00, 1.00it/s]
✅ Busca finalizada em 0.77 minutos.

----------------------------------------------------
| Cidades mais próximas de: São Paulo, SP
----------------------------------------------------
   cidade_proxima estado_proxima  distancia_km
0   São Caetano do Sul         SP         10.09
1        Guarulhos             SP         14.16
2          Diadema             SP         15.10
3      Santo André             SP         15.67
4           Osasco             SP         16.29
```

```bash
🔍 Buscando cidades próximas de 'Rio de Janeiro, RJ'...
📡 Buscando em raio de até 15 km com 40 pontos...
🌐 Rio de Janeiro, RJ (15 km): 100%|████████████| 40/40 [00:39<00:00, 1.00it/s]
📡 Buscando em raio de até 30 km com 40 pontos...
🌐 Rio de Janeiro, RJ (30 km): 100%|████████████| 40/40 [00:39<00:00, 1.00it/s]
✅ Busca finalizada em 1.5 minutos.

----------------------------------------------------
| Cidades mais próximas de: Rio de Janeiro, RJ
----------------------------------------------------
   cidade_proxima estado_proxima  distancia_km
0         Niterói             RJ          6.31
1           Neves             RJ         10.54
2  Duque de Caxias             RJ         19.14
3      São Gonçalo             RJ         20.49
4  Guia de Pacobaíba          RJ         21.42
```

## 🔧 Funcionalidades Avançadas

### Tratamento de Erros
- **Timeout handling**: Automatic retry com backoff exponencial
- **Rate limiting**: Respeita os limites da API do Nominatim
- **Geocoding fallback**: Múltiplas tentativas para geocodificação

### Otimização de Performance
- **Busca progressiva**: Expande o raio apenas quando necessário
- **Cache implícito**: Evita buscas redundantes
- **Progress tracking**: Barra de progresso detalhada

## 📋 Roadmap

- [ ] Suporte a múltiplos provedores de geocodificação
- [ ] Interface web para visualização dos resultados
- [ ] Exportação para outros formatos (JSON, Excel, GeoJSON)
- [ ] Cache local para otimizar buscas repetidas
- [ ] Suporte a busca por categoria (hospitais, escolas, etc.)

## ⚠️ Limitações e Considerações

- **API Rate Limiting**: O Nominatim tem limites de uso. Para uso intensivo, considere usar uma instância própria
- **Precisão dos Dados**: A qualidade dos resultados depende da completude dos dados do OpenStreetMap
- **Tempo de Execução**: Buscas com alta precisão podem demorar vários minutos

## 🙏 Agradecimentos

- [OpenStreetMap](https://www.openstreetmap.org/) pelos dados geográficos
- [Nominatim](https://nominatim.org/) pela API de geocodificação
- Comunidade [geopy](https://github.com/geopy/geopy) pela excelente biblioteca

## 📞 Contato

Se você tiver dúvidas ou sugestões, sinta-se à vontade para abrir uma issue ou entrar em contato.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Robert%20Guilherme%20Ferreira-blue?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/robert-guilherme-ferreira/)

---

**⭐ Se este projeto foi útil para você, considere dar uma estrela!**