# -*- coding: utf-8 -*-
from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)
app.secret_key = 'energy-check-secret-2024'

# Расширенная база данных с 19 энергетиками
energy_drinks = [
    {
        'id': 1,
        'name': 'Red Bull',
        'brand': 'Red Bull GmbH',
        'image': 'redbull.jpg',
        'volume': '250 мл',
        'caffeine': '80 мг',
        'sugar': '27 г',
        'calories': '110 ккал',
        'price': '150 ₽',
        'rating': 4.2,
        'description': 'Классический энергетический напиток из Австрии',
        'category': 'Классические',
        'taste': 'Оригинальный',
        'ingredients': [
            {'name': 'Кофеин', 'amount': '80 мг', 'danger': 'high', 'description': 'Стимулятор ЦНС'},
            {'name': 'Таурин', 'amount': '1000 мг', 'danger': 'medium', 'description': 'Аминокислота'},
            {'name': 'Сахар', 'amount': '27 г', 'danger': 'high', 'description': 'Быстрые углеводы'},
            {'name': 'Витамины B', 'amount': 'Комплекс', 'danger': 'low', 'description': 'B3, B5, B6, B12'},
            {'name': 'Глюкуронолактон', 'amount': '600 мг', 'danger': 'medium', 'description': 'Метаболит глюкозы'}
        ],
        'harm_level': 7,
        'max_daily': {'10-12': 0, '13-15': 0, '16-18': 1, '18-25': 2, '25-40': 2, '40+': 1},
        'warnings': ['Высокое содержание кофеина', 'Много сахара', 'Не рекомендуется детям'],
        'health_effects': 'Может вызывать учащенное сердцебиение, повышение давления, бессонницу',
        'energy_boost': 7,
        'duration': '3-4 часа',
        'best_for': 'Утренняя энергия, спорт'
    },
    {
        'id': 2,
        'name': 'Monster Energy',
        'brand': 'Monster Beverage',
        'image': 'monster.jpg',
        'volume': '500 мл',
        'caffeine': '160 мг',
        'sugar': '54 г',
        'calories': '210 ккал',
        'price': '180 ₽',
        'rating': 4.5,
        'description': 'Мощный энергетик из США',
        'category': 'Мощные',
        'taste': 'Классический',
        'ingredients': [
            {'name': 'Кофеин', 'amount': '160 мг', 'danger': 'high', 'description': 'Мощный стимулятор'},
            {'name': 'Таурин', 'amount': '2000 мг', 'danger': 'medium', 'description': 'Аминокислота'},
            {'name': 'Сахар', 'amount': '54 г', 'danger': 'high', 'description': 'Много сахара'},
            {'name': 'Женьшень', 'amount': '200 мг', 'danger': 'medium', 'description': 'Природный адаптоген'},
            {'name': 'L-карнитин', 'amount': '100 мг', 'danger': 'low', 'description': 'Для метаболизма'}
        ],
        'harm_level': 8,
        'max_daily': {'10-12': 0, '13-15': 0, '16-18': 0, '18-25': 1, '25-40': 1, '40+': 1},
        'warnings': ['Очень высокое содержание кофеина', 'Большой объем', 'Не для ежедневного употребления'],
        'health_effects': 'Риск передозировки кофеином, нагрузка на сердечно-сосудистую систему',
        'energy_boost': 9,
        'duration': '5-6 часов',
        'best_for': 'Ночная работа, экстремальный спорт'
    },
    {
        'id': 3,
        'name': 'Burn',
        'brand': 'Coca-Cola',
        'image': 'burn.jpg',
        'volume': '330 мл',
        'caffeine': '100 мг',
        'sugar': '37 г',
        'calories': '150 ккал',
        'price': '160 ₽',
        'rating': 4.0,
        'description': 'Стильный энергетик от Coca-Cola',
        'category': 'Премиум',
        'taste': 'Фруктовый микс',
        'ingredients': [
            {'name': 'Кофеин', 'amount': '100 мг', 'danger': 'high', 'description': 'Стимулятор'},
            {'name': 'Таурин', 'amount': '1200 мг', 'danger': 'medium', 'description': 'Аминокислота'},
            {'name': 'Сахар', 'amount': '37 г', 'danger': 'high', 'description': 'Углеводы'},
            {'name': 'Гуарана', 'amount': '50 мг', 'danger': 'medium', 'description': 'Природный стимулятор'}
        ],
        'harm_level': 6,
        'max_daily': {'10-12': 0, '13-15': 0, '16-18': 1, '18-25': 2, '25-40': 2, '40+': 1},
        'warnings': ['Содержит кофеин', 'Не рекомендуется при давлении'],
        'health_effects': 'Умеренное воздействие, может вызывать привыкание',
        'energy_boost': 6,
        'duration': '3-4 часа',
        'best_for': 'Учеба, работа'
    },
    {
        'id': 4,
        'name': 'Adrenaline Rush',
        'brand': 'PepsiCo',
        'image': 'adrenaline.jpg',
        'volume': '250 мл',
        'caffeine': '75 мг',
        'sugar': '30 г',
        'calories': '125 ккал',
        'price': '130 ₽',
        'rating': 3.8,
        'description': 'Доступный энергетик от PepsiCo',
        'category': 'Классические',
        'taste': 'Цитрусовый',
        'ingredients': [
            {'name': 'Кофеин', 'amount': '75 мг', 'danger': 'high', 'description': 'Стимулятор'},
            {'name': 'Таурин', 'amount': '800 мг', 'danger': 'medium', 'description': 'Аминокислота'},
            {'name': 'Сахар', 'amount': '30 г', 'danger': 'high', 'description': 'Углеводы'},
            {'name': 'Зеленый чай', 'amount': '100 мг', 'danger': 'low', 'description': 'Антиоксидант'}
        ],
        'harm_level': 5,
        'max_daily': {'10-12': 0, '13-15': 1, '16-18': 2, '18-25': 3, '25-40': 3, '40+': 2},
        'warnings': ['Содержит кофеин', 'Не превышайте дозу'],
        'health_effects': 'Относительно безопасен при умеренном потреблении',
        'energy_boost': 5,
        'duration': '2-3 часа',
        'best_for': 'Умеренная активность'
    },
    {
        'id': 5,
        'name': 'Gorilla Energy',
        'brand': 'Gorilla Energy',
        'image': 'gorilla.jpg',
        'volume': '500 мл',
        'caffeine': '180 мг',
        'sugar': '60 г',
        'calories': '240 ккал',
        'price': '200 ₽',
        'rating': 4.7,
        'description': 'Экстремальная энергия для максимальной производительности',
        'category': 'Мощные',
        'taste': 'Тропический',
        'ingredients': [
            {'name': 'Кофеин', 'amount': '180 мг', 'danger': 'high', 'description': 'Экстремальный стимулятор'},
            {'name': 'Таурин', 'amount': '2000 мг', 'danger': 'medium', 'description': 'Аминокислота'},
            {'name': 'Сахар', 'amount': '60 г', 'danger': 'high', 'description': 'Очень много сахара'},
            {'name': 'BCAA', 'amount': '500 мг', 'danger': 'low', 'description': 'Аминокислоты'},
            {'name': 'Креатин', 'amount': '1000 мг', 'danger': 'medium', 'description': 'Энергетический субстрат'}
        ],
        'harm_level': 9,
        'max_daily': {'10-12': 0, '13-15': 0, '16-18': 0, '18-25': 1, '25-40': 1, '40+': 0},
        'warnings': ['Экстремально высокий кофеин', 'Не для ежедневного использования', 'Запрещен подросткам'],
        'health_effects': 'Серьезная нагрузка на сердце, риск тахикардии и аритмии',
        'energy_boost': 10,
        'duration': '6-8 часов',
        'best_for': 'Экстремальные нагрузки'
    },
    {
        'id': 6,
        'name': 'E-ON Energy',
        'brand': 'E-ON Drinks',
        'image': 'eon.jpg',
        'volume': '330 мл',
        'caffeine': '90 мг',
        'sugar': '0 г',
        'calories': '5 ккал',
        'price': '140 ₽',
        'rating': 4.3,
        'description': 'Энергетик без сахара с натуральными подсластителями',
        'category': 'Без сахара',
        'taste': 'Лайм-мята',
        'ingredients': [
            {'name': 'Кофеин', 'amount': '90 мг', 'danger': 'high', 'description': 'Стимулятор'},
            {'name': 'Таурин', 'amount': '1000 мг', 'danger': 'medium', 'description': 'Аминокислота'},
            {'name': 'Стевия', 'amount': '50 мг', 'danger': 'low', 'description': 'Натуральный подсластитель'},
            {'name': 'Витамин C', 'amount': '80 мг', 'danger': 'low', 'description': 'Антиоксидант'}
        ],
        'harm_level': 4,
        'max_daily': {'10-12': 0, '13-15': 1, '16-18': 2, '18-25': 3, '25-40': 3, '40+': 2},
        'warnings': ['Содержит кофеин', 'Может вызвать расстройство ЖКТ'],
        'health_effects': 'Безопаснее аналогов за счет отсутствия сахара',
        'energy_boost': 5,
        'duration': '3-4 часа',
        'best_for': 'Диетическое питание'
    },
    {
        'id': 7,
        'name': 'Flash Up',
        'brand': 'Flash Energy',
        'image': 'flash.jpg',
        'volume': '450 мл',
        'caffeine': '140 мг',
        'sugar': '45 г',
        'calories': '185 ккал',
        'price': '170 ₽',
        'rating': 4.1,
        'description': 'Быстрый заряд энергии с витаминным комплексом',
        'category': 'Мощные',
        'taste': 'Энерджи микс',
        'ingredients': [
            {'name': 'Кофеин', 'amount': '140 мг', 'danger': 'high', 'description': 'Стимулятор'},
            {'name': 'Таурин', 'amount': '1500 мг', 'danger': 'medium', 'description': 'Аминокислота'},
            {'name': 'Сахар', 'amount': '45 г', 'danger': 'high', 'description': 'Углеводы'},
            {'name': 'Магний', 'amount': '100 мг', 'danger': 'low', 'description': 'Минерал'}
        ],
        'harm_level': 7,
        'max_daily': {'10-12': 0, '13-15': 0, '16-18': 1, '18-25': 2, '25-40': 2, '40+': 1},
        'warnings': ['Высокий кофеин и сахар', 'Не для диабетиков'],
        'health_effects': 'Риск скачков сахара в крови и обезвоживания',
        'energy_boost': 8,
        'duration': '4-5 часов',
        'best_for': 'Интенсивная работа'
    },
    {
        'id': 8,
        'name': 'Nature Boost',
        'brand': 'Green Energy',
        'image': 'nature.jpg',
        'volume': '250 мл',
        'caffeine': '50 мг',
        'sugar': '15 г',
        'calories': '65 ккал',
        'price': '190 ₽',
        'rating': 4.6,
        'description': 'Органический энергетик на основе зеленого чая',
        'category': 'Органик',
        'taste': 'Зеленый чай',
        'ingredients': [
            {'name': 'Кофеин из чая', 'amount': '50 мг', 'danger': 'medium', 'description': 'Мягкий стимулятор'},
            {'name': 'L-теанин', 'amount': '100 мг', 'danger': 'low', 'description': 'Для фокуса'},
            {'name': 'Мед', 'amount': '15 г', 'danger': 'low', 'description': 'Натуральный подсластитель'},
            {'name': 'Имбирь', 'amount': '50 мг', 'danger': 'low', 'description': 'Противовоспалительное'}
        ],
        'harm_level': 3,
        'max_daily': {'10-12': 1, '13-15': 2, '16-18': 3, '18-25': 4, '25-40': 4, '40+': 3},
        'warnings': ['Минимальный кофеин', 'Натуральный состав'],
        'health_effects': 'Самый безопасный вариант, мягкое воздействие',
        'energy_boost': 3,
        'duration': '2-3 часа',
        'best_for': 'Ежедневное использование'
    },
    {
        'id': 9,
        'name': 'Rockstar',
        'brand': 'Rockstar Inc.',
        'image': 'rockstar.jpg',
        'volume': '500 мл',
        'caffeine': '160 мг',
        'sugar': '58 г',
        'calories': '230 ккал',
        'price': '185 ₽',
        'rating': 4.4,
        'description': 'Американский энергетик для рок-звезд',
        'category': 'Мощные',
        'taste': 'Фруктовый пунш',
        'ingredients': [
            {'name': 'Кофеин', 'amount': '160 мг', 'danger': 'high', 'description': 'Мощный стимулятор'},
            {'name': 'Таурин', 'amount': '2000 мг', 'danger': 'medium', 'description': 'Аминокислота'},
            {'name': 'Сахар', 'amount': '58 г', 'danger': 'high', 'description': 'Много сахара'},
            {'name': 'Гинкго билоба', 'amount': '150 мг', 'danger': 'medium', 'description': 'Для памяти'}
        ],
        'harm_level': 8,
        'max_daily': {'10-12': 0, '13-15': 0, '16-18': 0, '18-25': 1, '25-40': 1, '40+': 1},
        'warnings': ['Очень высокий кофеин и сахар', 'Не для сердечников'],
        'health_effects': 'Сильная нагрузка на сердце и поджелудочную',
        'energy_boost': 9,
        'duration': '5-6 часов',
        'best_for': 'Концерты, вечеринки'
    },
    {
        'id': 10,
        'name': 'Drive Me',
        'brand': 'Russian Energy',
        'image': 'driveme.jpg',
        'volume': '330 мл',
        'caffeine': '95 мг',
        'sugar': '32 г',
        'calories': '135 ккал',
        'price': '120 ₽',
        'rating': 3.9,
        'description': 'Российский энергетик, оптимальное соотношение цена-качество',
        'category': 'Классические',
        'taste': 'Ягодный',
        'ingredients': [
            {'name': 'Кофеин', 'amount': '95 мг', 'danger': 'high', 'description': 'Стимулятор'},
            {'name': 'Таурин', 'amount': '1000 мг', 'danger': 'medium', 'description': 'Аминокислота'},
            {'name': 'Сахар', 'amount': '32 г', 'danger': 'high', 'description': 'Углеводы'},
            {'name': 'Витамин B12', 'amount': '2.5 мкг', 'danger': 'low', 'description': 'Для нервов'}
        ],
        'harm_level': 6,
        'max_daily': {'10-12': 0, '13-15': 0, '16-18': 1, '18-25': 2, '25-40': 2, '40+': 1},
        'warnings': ['Содержит кофеин', 'Среднее содержание сахара'],
        'health_effects': 'Умеренное воздействие при соблюдении дозировки',
        'energy_boost': 6,
        'duration': '3-4 часа',
        'best_for': 'Повседневное использование'
    },
    {
        'id': 11,
        'name': 'Tornado Energy',
        'brand': 'Global Drinks',
        'image': 'tornado.jpg',
        'volume': '500 мл',
        'caffeine': '150 мг',
        'sugar': '0 г',
        'calories': '8 ккал',
        'price': '155 ₽',
        'rating': 4.2,
        'description': 'Мощный без сахара с электролитами',
        'category': 'Без сахара',
        'taste': 'Цитрус-маракуйя',
        'ingredients': [
            {'name': 'Кофеин', 'amount': '150 мг', 'danger': 'high', 'description': 'Сильный стимулятор'},
            {'name': 'Таурин', 'amount': '1800 мг', 'danger': 'medium', 'description': 'Аминокислота'},
            {'name': 'Эритрит', 'amount': '5 г', 'danger': 'low', 'description': 'Сахарозаменитель'},
            {'name': 'Электролиты', 'amount': 'Комплекс', 'danger': 'low', 'description': 'Гидратация'}
        ],
        'harm_level': 5,
        'max_daily': {'10-12': 0, '13-15': 0, '16-18': 1, '18-25': 2, '25-40': 2, '40+': 1},
        'warnings': ['Высокий кофеин', 'Может вызвать обезвоживание'],
        'health_effects': 'Меньше вреда без сахара, но высокий кофеин',
        'energy_boost': 8,
        'duration': '4-5 часов',
        'best_for': 'Спорт, фитнес'
    },
    {
        'id': 12,
        'name': 'Genesis',
        'brand': 'Premium Energy',
        'image': 'genesis.jpg',
        'volume': '250 мл',
        'caffeine': '65 мг',
        'sugar': '20 г',
        'calories': '85 ккал',
        'price': '220 ₽',
        'rating': 4.8,
        'description': 'Премиальный энергетик с коллагеном',
        'category': 'Премиум',
        'taste': 'Гранат-асаи',
        'ingredients': [
            {'name': 'Кофеин', 'amount': '65 мг', 'danger': 'medium', 'description': 'Мягкий стимулятор'},
            {'name': 'Коллаген', 'amount': '1000 мг', 'danger': 'low', 'description': 'Для кожи'},
            {'name': 'Сахар', 'amount': '20 г', 'danger': 'medium', 'description': 'Умеренно'},
            {'name': 'Асаи', 'amount': '200 мг', 'danger': 'low', 'description': 'Суперфуд'}
        ],
        'harm_level': 3,
        'max_daily': {'10-12': 0, '13-15': 1, '16-18': 2, '18-25': 3, '25-40': 3, '40+': 2},
        'warnings': ['Содержит кофеин', 'Высокая цена'],
        'health_effects': 'Минимальный вред, полезные компоненты',
        'energy_boost': 4,
        'duration': '2-3 часа',
        'best_for': 'Офис, учеба'
    },
    {
        'id': 13,
        'name': 'Hell Energy',
        'brand': 'Hell Energy',
        'image': 'hell.jpg',
        'volume': '250 мл',
        'caffeine': '90 мг',
        'sugar': '28 г',
        'calories': '115 ккал',
        'price': '135 ₽',
        'rating': 4.0,
        'description': 'Венгерский энергетик с ярким характером',
        'category': 'Классические',
        'taste': 'Яблоко-киви',
        'ingredients': [
            {'name': 'Кофеин', 'amount': '90 мг', 'danger': 'high', 'description': 'Стимулятор'},
            {'name': 'Таурин', 'amount': '1000 мг', 'danger': 'medium', 'description': 'Аминокислота'},
            {'name': 'Сахар', 'amount': '28 г', 'danger': 'high', 'description': 'Углеводы'},
            {'name': 'L-карнитин', 'amount': '50 мг', 'danger': 'low', 'description': 'Метаболизм'}
        ],
        'harm_level': 6,
        'max_daily': {'10-12': 0, '13-15': 0, '16-18': 1, '18-25': 2, '25-40': 2, '40+': 1},
        'warnings': ['Стандартный кофеин', 'Не для детей'],
        'health_effects': 'Стандартное воздействие энергетика',
        'energy_boost': 6,
        'duration': '3-4 часа',
        'best_for': 'Учеба, работа'
    },
    {
        'id': 14,
        'name': 'Volt Energy',
        'brand': 'Power Drinks',
        'image': 'volt.jpg',
        'volume': '500 мл',
        'caffeine': '200 мг',
        'sugar': '0 г',
        'calories': '3 ккал',
        'price': '210 ₽',
        'rating': 4.5,
        'description': 'Сверхмощный без сахара для хардкорных пользователей',
        'category': 'Мощные',
        'taste': 'Бергамот-лайм',
        'ingredients': [
            {'name': 'Кофеин', 'amount': '200 мг', 'danger': 'high', 'description': 'Экстремальный'},
            {'name': 'Таурин', 'amount': '2500 мг', 'danger': 'medium', 'description': 'Максимум'},
            {'name': 'Сукролоза', 'amount': 'Следы', 'danger': 'low', 'description': 'Подсластитель'},
            {'name': 'Гуарана', 'amount': '300 мг', 'danger': 'high', 'description': 'Стимулятор'}
        ],
        'harm_level': 9,
        'max_daily': {'10-12': 0, '13-15': 0, '16-18': 0, '18-25': 1, '25-40': 1, '40+': 0},
        'warnings': ['Экстремальный кофеин!', 'Только опытным', 'Опасен для сердца'],
        'health_effects': 'Максимальный риск побочных эффектов',
        'energy_boost': 10,
        'duration': '6-8 часов',
        'best_for': 'Экстремальные ситуации'
    },
    {
        'id': 15,
        'name': 'GreenDay',
        'brand': 'Eco Energy',
        'image': 'greenday.jpg',
        'volume': '330 мл',
        'caffeine': '45 мг',
        'sugar': '0 г',
        'calories': '2 ккал',
        'price': '250 ₽',
        'rating': 4.7,
        'description': 'Органический с хлореллой и спирулиной',
        'category': 'Органик',
        'taste': 'Матча-мята',
        'ingredients': [
            {'name': 'Кофеин из матча', 'amount': '45 мг', 'danger': 'low', 'description': 'Природный'},
            {'name': 'Хлорелла', 'amount': '500 мг', 'danger': 'low', 'description': 'Суперфуд'},
            {'name': 'Спирулина', 'amount': '300 мг', 'danger': 'low', 'description': 'Белок'},
            {'name': 'Стевия', 'amount': 'Натур.', 'danger': 'low', 'description': 'Подсластитель'}
        ],
        'harm_level': 2,
        'max_daily': {'10-12': 1, '13-15': 2, '16-18': 3, '18-25': 5, '25-40': 5, '40+': 4},
        'warnings': ['Минимум кофеина', 'Полностью натуральный'],
        'health_effects': 'Самый безопасный, практически без вреда',
        'energy_boost': 2,
        'duration': '1-2 часа',
        'best_for': 'Ежедневно, подростки'
    },
    {
        'id': 16,
        'name': 'Black Hole',
        'brand': 'Cosmos Drinks',
        'image': 'blackhole.jpg',
        'volume': '250 мл',
        'caffeine': '120 мг',
        'sugar': '35 г',
        'calories': '145 ккал',
        'price': '165 ₽',
        'rating': 4.3,
        'description': 'Загадочный энергетик с активированным углем',
        'category': 'Премиум',
        'taste': 'Черная смородина',
        'ingredients': [
            {'name': 'Кофеин', 'amount': '120 мг', 'danger': 'high', 'description': 'Сильный'},
            {'name': 'Акт. уголь', 'amount': '200 мг', 'danger': 'low', 'description': 'Детокс'},
            {'name': 'Сахар', 'amount': '35 г', 'danger': 'high', 'description': 'Углеводы'},
            {'name': 'Черника', 'amount': '100 мг', 'danger': 'low', 'description': 'Антиоксидант'}
        ],
        'harm_level': 7,
        'max_daily': {'10-12': 0, '13-15': 0, '16-18': 1, '18-25': 2, '25-40': 2, '40+': 1},
        'warnings': ['Высокий кофеин', 'Уголь влияет на лекарства'],
        'health_effects': 'Необычный состав, уголь снижает действие препаратов',
        'energy_boost': 7,
        'duration': '4-5 часов',
        'best_for': 'Детокс-программы'
    },
    {
        'id': 17,
        'name': 'Ozверин',
        'brand': 'ОЗВЕРИН',
        'image': 'ozverin.jpg',
        'volume': '330 мл',
        'caffeine': '85 мг',
        'sugar': '25 г',
        'calories': '105 ккал',
        'price': '125 ₽',
        'rating': 4.1,
        'description': 'Российский энергетик с экстрактом элеутерококка',
        'category': 'Классические',
        'taste': 'Лесные ягоды',
        'ingredients': [
            {'name': 'Кофеин', 'amount': '85 мг', 'danger': 'high', 'description': 'Стимулятор ЦНС'},
            {'name': 'Таурин', 'amount': '900 мг', 'danger': 'medium', 'description': 'Аминокислота'},
            {'name': 'Сахар', 'amount': '25 г', 'danger': 'medium', 'description': 'Умеренно'},
            {'name': 'Элеутерококк', 'amount': '150 мг', 'danger': 'medium', 'description': 'Адаптоген'},
            {'name': 'Витамин B6', 'amount': '2 мг', 'danger': 'low', 'description': 'Метаболизм'}
        ],
        'harm_level': 5,
        'max_daily': {'10-12': 0, '13-15': 0, '16-18': 1, '18-25': 3, '25-40': 3, '40+': 2},
        'warnings': ['Содержит кофеин', 'Умеренный сахар', 'Не для детей'],
        'health_effects': 'Сбалансированный состав, природные адаптогены',
        'energy_boost': 6,
        'duration': '3-4 часа',
        'best_for': 'Работа, учеба, спорт'
    },
    {
        'id': 18,
        'name': 'Lit Energy',
        'brand': 'Lit Energy Drink',
        'image': 'lit.jpg',
        'volume': '473 мл',
        'caffeine': '170 мг',
        'sugar': '0 г',
        'calories': '10 ккал',
        'price': '240 ₽',
        'rating': 4.6,
        'description': 'Премиальный энергетик без сахара с BCAA и электролитами',
        'category': 'Премиум',
        'taste': 'Манго-личи',
        'ingredients': [
            {'name': 'Кофеин', 'amount': '170 мг', 'danger': 'high', 'description': 'Мощный стимулятор'},
            {'name': 'BCAA', 'amount': '3000 мг', 'danger': 'low', 'description': 'Для мышц'},
            {'name': 'Таурин', 'amount': '1500 мг', 'danger': 'medium', 'description': 'Аминокислота'},
            {'name': 'Электролиты', 'amount': 'Комплекс', 'danger': 'low', 'description': 'Калий, магний, натрий'},
            {'name': 'Витамин D3', 'amount': '1000 МЕ', 'danger': 'low', 'description': 'Иммунитет'}
        ],
        'harm_level': 6,
        'max_daily': {'10-12': 0, '13-15': 0, '16-18': 0, '18-25': 1, '25-40': 2, '40+': 1},
        'warnings': ['Высокий кофеин', 'Большой объем', 'Премиум-сегмент'],
        'health_effects': 'Хороший состав для спортсменов, но высокий кофеин',
        'energy_boost': 9,
        'duration': '5-6 часов',
        'best_for': 'Интенсивные тренировки, киберспорт'
    },
    {
        'id': 19,
        'name': 'Байкал',
        'brand': 'Черноголовка',
        'image': 'baikal.jpg',
        'volume': '330 мл',
        'caffeine': '40 мг',
        'sugar': '22 г',
        'calories': '90 ккал',
        'price': '90 ₽',
        'rating': 4.4,
        'description': 'Легендарный напиток на натуральной основе с травами',
        'category': 'Органик',
        'taste': 'Травяной',
        'ingredients': [
            {'name': 'Кофеин', 'amount': '40 мг', 'danger': 'medium', 'description': 'Мягкий природный кофеин'},
            {'name': 'Экстракт элеутерококка', 'amount': '100 мг', 'danger': 'low',
             'description': 'Природный адаптоген'},
            {'name': 'Сахар', 'amount': '22 г', 'danger': 'medium', 'description': 'Умеренное содержание'},
            {'name': 'Экстракт зверобоя', 'amount': '50 мг', 'danger': 'low', 'description': 'Тонизирующее'},
            {'name': 'Экстракт солодки', 'amount': '30 мг', 'danger': 'low', 'description': 'Вкусовой компонент'},
            {'name': 'Эфирное масло мяты', 'amount': 'Следы', 'danger': 'low', 'description': 'Освежающий эффект'}
        ],
        'harm_level': 3,
        'max_daily': {'10-12': 0, '13-15': 2, '16-18': 3, '18-25': 4, '25-40': 4, '40+': 3},
        'warnings': [
            'Содержит натуральные травы',
            'Минимальный кофеин',
            'Проверенный временем состав'
        ],
        'health_effects': 'Натуральный состав, мягкое тонизирующее действие, минимум побочных эффектов',
        'energy_boost': 3,
        'duration': '2-3 часа',
        'best_for': 'Ежедневное использование, офис, учеба'
    }
]


@app.route('/')
def index():
    sort_by = request.args.get('sort', 'name')
    category = request.args.get('category', 'all')
    search = request.args.get('search', '').lower()

    filtered_drinks = energy_drinks.copy()

    # Поиск
    if search:
        filtered_drinks = [d for d in filtered_drinks if
                           search in d['name'].lower() or
                           search in d['brand'].lower() or
                           search in d['description'].lower()]

    # Фильтрация по категории
    if category != 'all':
        filtered_drinks = [d for d in filtered_drinks if d.get('category', '').lower() == category.lower()]

    # Сортировка
    if sort_by == 'name':
        filtered_drinks.sort(key=lambda x: x['name'])
    elif sort_by == 'harm':
        filtered_drinks.sort(key=lambda x: x['harm_level'])
    elif sort_by == 'rating':
        filtered_drinks.sort(key=lambda x: x['rating'], reverse=True)
    elif sort_by == 'caffeine':
        filtered_drinks.sort(key=lambda x: int(x['caffeine'].split()[0]), reverse=True)
    elif sort_by == 'price':
        filtered_drinks.sort(key=lambda x: int(x['price'].split()[0]))

    return render_template('index.html', drinks=filtered_drinks, current_sort=sort_by,
                           current_category=category, search_query=search)


@app.route('/drink/<int:drink_id>')
def drink_detail(drink_id):
    age = request.args.get('age', '18-25')
    drink = next((d for d in energy_drinks if d['id'] == drink_id), None)
    if drink:
        max_daily = drink['max_daily'].get(age, 0)
        similar = [d for d in energy_drinks if d['id'] != drink_id and d['category'] == drink.get('category')][:3]
        return render_template('detail.html', drink=drink, age=age, max_daily=max_daily, similar=similar)
    return render_template('404.html'), 404


@app.route('/api/drinks')
def api_drinks():
    return jsonify(energy_drinks)


@app.route('/api/drink/<int:drink_id>')
def api_drink(drink_id):
    age = request.args.get('age', '18-25')
    drink = next((d for d in energy_drinks if d['id'] == drink_id), None)
    if drink:
        result = drink.copy()
        result['max_daily_for_age'] = drink['max_daily'].get(age, 0)
        return jsonify(result)
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)