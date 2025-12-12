import pandas as pd
import random
from datetime import datetime, timedelta

# Configurações Globais
NUM_RECORDS = 2500
OUTPUT_FILE = 'dataset_esports_v2.xlsx'

TEAMS_CONFIG = {
    'Team Liquid': {'region': 'NA/EU', 'games': ['Dota 2', 'CS2', 'Valorant'], 'tier_mult': 1.2, 'win_rate': 0.8},
    'OG':          {'region': 'EU',    'games': ['Dota 2'],                 'tier_mult': 1.5, 'win_rate': 0.9},
    'T1':          {'region': 'KR',    'games': ['League of Legends'],      'tier_mult': 1.4, 'win_rate': 0.95},
    'LOUD':        {'region': 'BR',    'games': ['Valorant', 'LoL'],        'tier_mult': 1.0, 'win_rate': 0.7},
    'G2 Esports':  {'region': 'EU',    'games': ['LoL', 'CS2', 'Rocket League'], 'tier_mult': 1.3, 'win_rate': 0.75},
    'Sentinels':   {'region': 'NA',    'games': ['Valorant', 'Halo'],       'tier_mult': 1.1, 'win_rate': 0.6},
    'FURIA':       {'region': 'BR',    'games': ['CS2', 'Rocket League'],   'tier_mult': 0.9, 'win_rate': 0.5},
    'Fnatic':      {'region': 'EU',    'games': ['Valorant', 'LoL', 'CS2'], 'tier_mult': 1.3, 'win_rate': 0.65},
    'Team Spirit': {'region': 'EU',    'games': ['Dota 2', 'CS2'],          'tier_mult': 1.5, 'win_rate': 0.85}
}

GENRE_MAP = {
    'LoL': 'MOBA', 'League of Legends': 'MOBA', 'Dota 2': 'MOBA',
    'CS2': 'FPS', 'Valorant': 'FPS', 'Rainbow Six': 'FPS', 'Halo': 'FPS',
    'Rocket League': 'Sports'
}

BASE_PRIZE_POOL = {
    'Dota 2': 15_000_000, 'LoL': 2_500_000, 'League of Legends': 2_500_000,
    'CS2': 1_200_000, 'Valorant': 1_000_000, 'Rocket League': 500_000, 'Halo': 300_000
}

TOURNAMENT_TYPES = ['Mundial', 'Regional', 'Major', 'Qualifier', 'Showmatch']

def get_earnings(game, position, team_multiplier, region):
    base = BASE_PRIZE_POOL.get(game, 100_000)
    
    if position == 1:
        share = 0.55
        share *= team_multiplier
        if region == 'BR': share *= 0.6
    elif position == 2:
        share = 0.25
    elif position <= 4:
        share = 0.10
    else:
        return random.uniform(2000, 15000)

    return base * share * random.uniform(0.9, 1.1)

def generate_data():
    data = []
    start_date = datetime(2021, 1, 1)
    days_range = (datetime(2025, 12, 30) - start_date).days

    for _ in range(NUM_RECORDS):
        team_name = random.choice(list(TEAMS_CONFIG.keys()))
        team_stats = TEAMS_CONFIG[team_name]
        game = random.choice(team_stats['games'])
        
        if random.random() < team_stats['win_rate']:
            pos = random.randint(1, 4)
        else:
            pos = random.randint(5, 16)

        entry = {
            'Data': start_date + timedelta(days=random.randint(0, days_range)),
            'Organizacao': team_name,
            'Regiao': team_stats['region'],
            'Jogo': game,
            'Genero': GENRE_MAP.get(game, 'Outros'),
            'Tipo_Torneio': random.choice(TOURNAMENT_TYPES),
            'Posicao': pos,
            'Premiacao_USD': round(get_earnings(game, pos, team_stats['tier_mult'], team_stats['region']), 2)
        }
        data.append(entry)

    return pd.DataFrame(data)

if __name__ == "__main__":
    print(f"Gerando {NUM_RECORDS} registros...")
    df = generate_data()
    df = df.sort_values(by='Data')
    df.to_excel(OUTPUT_FILE, index=False)
    print(f"Arquivo '{OUTPUT_FILE}' gerado com sucesso.")