# site_app/management/commands/seed_data.py

import requests
from django.core.management.base import BaseCommand
from site_app.models import Characters, Starships

class Command(BaseCommand):
    help = 'Загружает упрощённые данные персонажей и кораблей из SWAPI'

    def handle(self, *args, **options):
        self.stdout.write('Очистка базы...')
        Characters.objects.all().delete()
        Starships.objects.all().delete()

        self.stdout.write('Загрузка данных из SWAPI...')
        starship_cache = {}
        page = 1

        while True:
            resp = requests.get(f'https://swapi.dev/api/people/?page={page}')
            if resp.status_code != 200:
                break

            data = resp.json()
            if not data['results']:
                break

            for person in data['results']:
                # Раса
                species_name = 'Human'
                if person['species']:
                    try:
                        species_resp = requests.get(person['species'][0])
                        if species_resp.status_code == 200:
                            species_name = species_resp.json().get('name', 'Human')
                    except:
                        pass

                # Корабль (первый)
                starship_obj = None
                if person['starships']:
                    url = person['starships'][0]
                    if url not in starship_cache:
                        try:
                            ship_resp = requests.get(url)
                            if ship_resp.status_code == 200:
                                s = ship_resp.json()
                                starship_obj = Starships.objects.create(
                                    name=s['name'],
                                    model=s['model'],
                                    manufacturer=s.get('manufacturer', ''),
                                    starship_class=s.get('starship_class', '')
                                )
                                starship_cache[url] = starship_obj
                            else:
                                starship_cache[url] = None
                        except:
                            starship_cache[url] = None
                    else:
                        starship_obj = starship_cache[url]

                # Персонаж
                Characters.objects.create(
                    name=person['name'],
                    height=person['height'],
                    gender=person['gender'],
                    species=species_name,
                    starship=starship_obj
                )

            if not data.get('next'):
                break
            page += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Загружено {Characters.objects.count()} персонажей и '
                f'{Starships.objects.count()} кораблей (упрощённый набор данных).'
            )
        )