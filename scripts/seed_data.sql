
INSERT INTO tags (id, name, level, parent_id, created_at, updated_at) VALUES
('a1b2c3d4-e5f6-4a5b-8c9d-0e1f2a3b4c5d', 'Торговля', 1, NULL, NOW(), NOW()),
('b2c3d4e5-f6a7-4b5c-9d0e-1f2a3b4c5d6e', 'Питание', 1, NULL, NOW(), NOW()),
('c3d4e5f6-a7b8-4c5d-0e1f-2a3b4c5d6e7f', 'Услуги', 1, NULL, NOW(), NOW()),
('d4e5f6a7-b8c9-4d5e-1f2a-3b4c5d6e7f8a', 'Культура', 1, NULL, NOW(), NOW());

INSERT INTO tags (id, name, level, parent_id, created_at, updated_at) VALUES
('e5f6a7b8-c9d0-4e5f-2a3b-4c5d6e7f8a9b', 'Электроника и техника', 2, 'a1b2c3d4-e5f6-4a5b-8c9d-0e1f2a3b4c5d', NOW(), NOW()),
('f6a7b8c9-d0e1-4f5a-3b4c-5d6e7f8a9b0c', 'Одежда и обувь', 2, 'a1b2c3d4-e5f6-4a5b-8c9d-0e1f2a3b4c5d', NOW(), NOW()),
('a7b8c9d0-e1f2-4a5b-4c5d-6e7f8a9b0c1d', 'Продукты питания', 2, 'a1b2c3d4-e5f6-4a5b-8c9d-0e1f2a3b4c5d', NOW(), NOW()),
('b8c9d0e1-f2a3-4b5c-5d6e-7f8a9b0c1d2e', 'Книги и канцтовары', 2, 'a1b2c3d4-e5f6-4a5b-8c9d-0e1f2a3b4c5d', NOW(), NOW());

INSERT INTO tags (id, name, level, parent_id, created_at, updated_at) VALUES
('c9d0e1f2-a3b4-4c5d-6e7f-8a9b0c1d2e3f', 'Рестораны', 2, 'b2c3d4e5-f6a7-4b5c-9d0e-1f2a3b4c5d6e', NOW(), NOW()),
('d0e1f2a3-b4c5-4d5e-7f8a-9b0c1d2e3f4a', 'Кафе и кофейни', 2, 'b2c3d4e5-f6a7-4b5c-9d0e-1f2a3b4c5d6e', NOW(), NOW()),
('e1f2a3b4-c5d6-4e5f-8a9b-0c1d2e3f4a5b', 'Фастфуд', 2, 'b2c3d4e5-f6a7-4b5c-9d0e-1f2a3b4c5d6e', NOW(), NOW()),
('f2a3b4c5-d6e7-4f5a-9b0c-1d2e3f4a5b6c', 'Бары и пабы', 2, 'b2c3d4e5-f6a7-4b5c-9d0e-1f2a3b4c5d6e', NOW(), NOW());

INSERT INTO tags (id, name, level, parent_id, created_at, updated_at) VALUES
('a3b4c5d6-e7f8-4a5b-0c1d-2e3f4a5b6c7d', 'Красота и здоровье', 2, 'c3d4e5f6-a7b8-4c5d-0e1f-2a3b4c5d6e7f', NOW(), NOW()),
('b4c5d6e7-f8a9-4b5c-1d2e-3f4a5b6c7d8e', 'Медицина', 2, 'c3d4e5f6-a7b8-4c5d-0e1f-2a3b4c5d6e7f', NOW(), NOW()),
('c5d6e7f8-a9b0-4c5d-2e3f-4a5b6c7d8e9f', 'Образование', 2, 'c3d4e5f6-a7b8-4c5d-0e1f-2a3b4c5d6e7f', NOW(), NOW()),
('d6e7f8a9-b0c1-4d5e-3f4a-5b6c7d8e9f0a', 'Финансы', 2, 'c3d4e5f6-a7b8-4c5d-0e1f-2a3b4c5d6e7f', NOW(), NOW());

INSERT INTO tags (id, name, level, parent_id, created_at, updated_at) VALUES
('e7f8a9b0-c1d2-4e5f-4a5b-6c7d8e9f0a1b', 'Музеи', 2, 'd4e5f6a7-b8c9-4d5e-1f2a-3b4c5d6e7f8a', NOW(), NOW()),
('f8a9b0c1-d2e3-4f5a-5b6c-7d8e9f0a1b2c', 'Театры и кино', 2, 'd4e5f6a7-b8c9-4d5e-1f2a-3b4c5d6e7f8a', NOW(), NOW()),
('a9b0c1d2-e3f4-4a5b-6c7d-8e9f0a1b2c3d', 'Выставочные залы', 2, 'd4e5f6a7-b8c9-4d5e-1f2a-3b4c5d6e7f8a', NOW(), NOW());

INSERT INTO tags (id, name, level, parent_id, created_at, updated_at) VALUES
('b0c1d2e3-f4a5-4b5c-7d8e-9f0a1b2c3d4e', 'Компьютеры и ноутбуки', 3, 'e5f6a7b8-c9d0-4e5f-2a3b-4c5d6e7f8a9b', NOW(), NOW()),
('c1d2e3f4-a5b6-4c5d-8e9f-0a1b2c3d4e5f', 'Смартфоны и гаджеты', 3, 'e5f6a7b8-c9d0-4e5f-2a3b-4c5d6e7f8a9b', NOW(), NOW()),
('d2e3f4a5-b6c7-4d5e-9f0a-1b2c3d4e5f6a', 'Бытовая техника', 3, 'e5f6a7b8-c9d0-4e5f-2a3b-4c5d6e7f8a9b', NOW(), NOW());

INSERT INTO tags (id, name, level, parent_id, created_at, updated_at) VALUES
('e3f4a5b6-c7d8-4e5f-0a1b-2c3d4e5f6a7b', 'Мужская одежда', 3, 'f6a7b8c9-d0e1-4f5a-3b4c-5d6e7f8a9b0c', NOW(), NOW()),
('f4a5b6c7-d8e9-4f5a-1b2c-3d4e5f6a7b8c', 'Женская одежда', 3, 'f6a7b8c9-d0e1-4f5a-3b4c-5d6e7f8a9b0c', NOW(), NOW()),
('a5b6c7d8-e9f0-4a5b-2c3d-4e5f6a7b8c9d', 'Спортивная одежда', 3, 'f6a7b8c9-d0e1-4f5a-3b4c-5d6e7f8a9b0c', NOW(), NOW());

INSERT INTO tags (id, name, level, parent_id, created_at, updated_at) VALUES
('b6c7d8e9-f0a1-4b5c-3d4e-5f6a7b8c9d0e', 'Супермаркеты', 3, 'a7b8c9d0-e1f2-4a5b-4c5d-6e7f8a9b0c1d', NOW(), NOW()),
('c7d8e9f0-a1b2-4c5d-4e5f-6a7b8c9d0e1f', 'Мини-маркеты', 3, 'a7b8c9d0-e1f2-4a5b-4c5d-6e7f8a9b0c1d', NOW(), NOW()),
('d8e9f0a1-b2c3-4d5e-5f6a-7b8c9d0e1f2a', 'Специализированные магазины', 3, 'a7b8c9d0-e1f2-4a5b-4c5d-6e7f8a9b0c1d', NOW(), NOW());

INSERT INTO tags (id, name, level, parent_id, created_at, updated_at) VALUES
('e9f0a1b2-c3d4-4e5f-6a7b-8c9d0e1f2a3b', 'Европейская кухня', 3, 'c9d0e1f2-a3b4-4c5d-6e7f-8a9b0c1d2e3f', NOW(), NOW()),
('f0a1b2c3-d4e5-4f5a-7b8c-9d0e1f2a3b4c', 'Азиатская кухня', 3, 'c9d0e1f2-a3b4-4c5d-6e7f-8a9b0c1d2e3f', NOW(), NOW()),
('a1b2c3d4-e5f6-4a5b-8c9d-0e1f2a3b4c5e', 'Русская кухня', 3, 'c9d0e1f2-a3b4-4c5d-6e7f-8a9b0c1d2e3f', NOW(), NOW());

INSERT INTO tags (id, name, level, parent_id, created_at, updated_at) VALUES
('b2c3d4e5-f6a7-4b5c-9d0e-1f2a3b4c5d6f', 'Салоны красоты', 3, 'a3b4c5d6-e7f8-4a5b-0c1d-2e3f4a5b6c7d', NOW(), NOW()),
('c3d4e5f6-a7b8-4c5d-0e1f-2a3b4c5d6e7a', 'Фитнес-центры', 3, 'a3b4c5d6-e7f8-4a5b-0c1d-2e3f4a5b6c7d', NOW(), NOW()),
('d4e5f6a7-b8c9-4d5e-1f2a-3b4c5d6e7f8b', 'СПА-салоны', 3, 'a3b4c5d6-e7f8-4a5b-0c1d-2e3f4a5b6c7d', NOW(), NOW());

INSERT INTO tags (id, name, level, parent_id, created_at, updated_at) VALUES
('e5f6a7b8-c9d0-4e5f-2a3b-4c5d6e7f8a9c', 'Книжные магазины', 3, 'b8c9d0e1-f2a3-4b5c-5d6e-7f8a9b0c1d2e', NOW(), NOW()),
('f6a7b8c9-d0e1-4f5a-3b4c-5d6e7f8a9b0d', 'Канцелярские товары', 3, 'b8c9d0e1-f2a3-4b5c-5d6e-7f8a9b0c1d2e', NOW(), NOW());






INSERT INTO buildings (id, name, full_address, latitude, longitude, location, created_at, updated_at) VALUES
('7a8b9c0d-1e2f-4a5b-8c9d-0e1f2a3b4c5d', 'Невский проспект, 35', 'Санкт-Петербург, Невский проспект, 35', 59.934186, 30.332640, ST_SetSRID(ST_MakePoint(30.332640, 59.934186), 4326), NOW(), NOW()),
('8b9c0d1e-2f3a-4b5c-9d0e-1f2a3b4c5d6e', 'Государственный Эрмитаж', 'Санкт-Петербург, Дворцовая площадь, 2', 59.939864, 30.314566, ST_SetSRID(ST_MakePoint(30.314566, 59.939864), 4326), NOW(), NOW()),
('9c0d1e2f-3a4b-4c5d-0e1f-2a3b4c5d6e7f', 'улица Арбат, 2/1', 'Москва, улица Арбат, 2/1', 55.752227, 37.599386, ST_SetSRID(ST_MakePoint(37.599386, 55.752227), 4326), NOW(), NOW()),
('0d1e2f3a-4b5c-4d5e-1f2a-3b4c5d6e7f8a', 'Собор Успения Пресвятой Богородицы', 'Москва, Кремлёвская набережная, 1с12', 55.750935, 37.617013, ST_SetSRID(ST_MakePoint(37.617013, 55.750935), 4326), NOW(), NOW());






INSERT INTO organizations (id, name, building_id, created_at, updated_at) VALUES
('1e2f3a4b-5c6d-4e5f-2a3b-4c5d6e7f8a9b', 'ТехноЦентр "Северная Столица"', '7a8b9c0d-1e2f-4a5b-8c9d-0e1f2a3b4c5d', NOW(), NOW());

INSERT INTO organization_phones (id, phone_number, organization_id, created_at, updated_at) VALUES
('2f3a4b5c-6d7e-4f5a-3b4c-5d6e7f8a9b0c', '+7 (800) 555-35-35', '1e2f3a4b-5c6d-4e5f-2a3b-4c5d6e7f8a9b', NOW(), NOW()),
('3a4b5c6d-7e8f-4a5b-4c5d-6e7f8a9b0c1d', '+7 (800) 555-35-36', '1e2f3a4b-5c6d-4e5f-2a3b-4c5d6e7f8a9b', NOW(), NOW());

INSERT INTO organization_tags (organization_id, tag_id) VALUES
('1e2f3a4b-5c6d-4e5f-2a3b-4c5d6e7f8a9b', 'a1b2c3d4-e5f6-4a5b-8c9d-0e1f2a3b4c5d'), -- Торговля (уровень 1)
('1e2f3a4b-5c6d-4e5f-2a3b-4c5d6e7f8a9b', 'b0c1d2e3-f4a5-4b5c-7d8e-9f0a1b2c3d4e'); -- Компьютеры и ноутбуки (уровень 3)

INSERT INTO organizations (id, name, building_id, created_at, updated_at) VALUES
('4b5c6d7e-8f9a-4b5c-5d6e-7f8a9b0c1d2e', 'Ресторан "Петровский причал"', '7a8b9c0d-1e2f-4a5b-8c9d-0e1f2a3b4c5d', NOW(), NOW());

INSERT INTO organization_phones (id, phone_number, organization_id, created_at, updated_at) VALUES
('5c6d7e8f-9a0b-4c5d-6e7f-8a9b0c1d2e3f', '+7 (926) 594-49-70', '4b5c6d7e-8f9a-4b5c-5d6e-7f8a9b0c1d2e', NOW(), NOW()),
('6d7e8f9a-0b1c-4d5e-7f8a-9b0c1d2e3f4a', '+7 (812) 555-19-84', '4b5c6d7e-8f9a-4b5c-5d6e-7f8a9b0c1d2e', NOW(), NOW()),
('7e8f9a0b-1c2d-4e5f-8a9b-0c1d2e3f4a5b', '+7 (222) 222-22-22', '4b5c6d7e-8f9a-4b5c-5d6e-7f8a9b0c1d2e', NOW(), NOW());

INSERT INTO organization_tags (organization_id, tag_id) VALUES
('4b5c6d7e-8f9a-4b5c-5d6e-7f8a9b0c1d2e', 'a1b2c3d4-e5f6-4a5b-8c9d-0e1f2a3b4c5e'); -- Русская кухня (уровень 3)

INSERT INTO organizations (id, name, building_id, created_at, updated_at) VALUES
('8f9a0b1c-2d3e-4f5a-9b0c-1d2e3f4a5b6c', 'Сувенирная лавка "Царская коллекция"', '8b9c0d1e-2f3a-4b5c-9d0e-1f2a3b4c5d6e', NOW(), NOW());

INSERT INTO organization_phones (id, phone_number, organization_id, created_at, updated_at) VALUES
('9a0b1c2d-3e4f-4a5b-0c1d-2e3f4a5b6c7d', '+7 (100) 555-30-01', '8f9a0b1c-2d3e-4f5a-9b0c-1d2e3f4a5b6c', NOW(), NOW());

INSERT INTO organization_tags (organization_id, tag_id) VALUES
('8f9a0b1c-2d3e-4f5a-9b0c-1d2e3f4a5b6c', 'd4e5f6a7-b8c9-4d5e-1f2a-3b4c5d6e7f8a'), -- Культура (уровень 1)
('8f9a0b1c-2d3e-4f5a-9b0c-1d2e3f4a5b6c', 'e7f8a9b0-c1d2-4e5f-4a5b-6c7d8e9f0a1b'); -- Музеи (уровень 2)

INSERT INTO organizations (id, name, building_id, created_at, updated_at) VALUES
('0b1c2d3e-4f5a-4b5c-1d2e-3f4a5b6c7d8e', 'Кофейня "Эрмитажный двор"', '8b9c0d1e-2f3a-4b5c-9d0e-1f2a3b4c5d6e', NOW(), NOW());

INSERT INTO organization_phones (id, phone_number, organization_id, created_at, updated_at) VALUES
('1c2d3e4f-5a6b-4c5d-2e3f-4a5b6c7d8e9f', '+7 (812) 555-40-01', '0b1c2d3e-4f5a-4b5c-1d2e-3f4a5b6c7d8e', NOW(), NOW()),
('2d3e4f5a-6b7c-4d5e-3f4a-5b6c7d8e9f0a', '+7 (812) 555-40-02', '0b1c2d3e-4f5a-4b5c-1d2e-3f4a5b6c7d8e', NOW(), NOW());

INSERT INTO organization_tags (organization_id, tag_id) VALUES
('0b1c2d3e-4f5a-4b5c-1d2e-3f4a5b6c7d8e', 'd0e1f2a3-b4c5-4d5e-7f8a-9b0c1d2e3f4a'); -- Кафе и кофейни (уровень 2)

INSERT INTO organizations (id, name, building_id, created_at, updated_at) VALUES
('3e4f5a6b-7c8d-4e5f-4a5b-6c7d8e9f0a1b', 'Бутик "Арбатский шик"', '9c0d1e2f-3a4b-4c5d-0e1f-2a3b4c5d6e7f', NOW(), NOW());

INSERT INTO organization_phones (id, phone_number, organization_id, created_at, updated_at) VALUES
('4f5a6b7c-8d9e-4f5a-5b6c-7d8e9f0a1b2c', '+7 (495) 555-50-01', '3e4f5a6b-7c8d-4e5f-4a5b-6c7d8e9f0a1b', NOW(), NOW());

INSERT INTO organization_tags (organization_id, tag_id) VALUES
('3e4f5a6b-7c8d-4e5f-4a5b-6c7d8e9f0a1b', 'f4a5b6c7-d8e9-4f5a-1b2c-3d4e5f6a7b8c'); -- Женская одежда (уровень 3)

INSERT INTO organizations (id, name, building_id, created_at, updated_at) VALUES
('5a6b7c8d-9e0f-4a5b-6c7d-8e9f0a1b2c3d', 'Салон красоты "Арбатский стиль"', '9c0d1e2f-3a4b-4c5d-0e1f-2a3b4c5d6e7f', NOW(), NOW());

INSERT INTO organization_phones (id, phone_number, organization_id, created_at, updated_at) VALUES
('6b7c8d9e-0f1a-4b5c-7d8e-9f0a1b2c3d4e', '+7 (495) 555-60-01', '5a6b7c8d-9e0f-4a5b-6c7d-8e9f0a1b2c3d', NOW(), NOW()),
('7c8d9e0f-1a2b-4c5d-8e9f-0a1b2c3d4e5f', '+7 (495) 555-60-02', '5a6b7c8d-9e0f-4a5b-6c7d-8e9f0a1b2c3d', NOW(), NOW()),
('8d9e0f1a-2b3c-4d5e-9f0a-1b2c3d4e5f6a', '+7 (495) 555-60-03', '5a6b7c8d-9e0f-4a5b-6c7d-8e9f0a1b2c3d', NOW(), NOW());

INSERT INTO organization_tags (organization_id, tag_id) VALUES
('5a6b7c8d-9e0f-4a5b-6c7d-8e9f0a1b2c3d', 'c3d4e5f6-a7b8-4c5d-0e1f-2a3b4c5d6e7f'), -- Услуги (уровень 1)
('5a6b7c8d-9e0f-4a5b-6c7d-8e9f0a1b2c3d', 'b2c3d4e5-f6a7-4b5c-9d0e-1f2a3b4c5d6f'); -- Салоны красоты (уровень 3)

INSERT INTO organizations (id, name, building_id, created_at, updated_at) VALUES
('9e0f1a2b-3c4d-4e5f-0a1b-2c3d4e5f6a7b', 'Книжная галерея "Кремлёвские страницы"', '0d1e2f3a-4b5c-4d5e-1f2a-3b4c5d6e7f8a', NOW(), NOW());

INSERT INTO organization_phones (id, phone_number, organization_id, created_at, updated_at) VALUES
('0f1a2b3c-4d5e-4f5a-1b2c-3d4e5f6a7b8c', '+7 (495) 555-70-01', '9e0f1a2b-3c4d-4e5f-0a1b-2c3d4e5f6a7b', NOW(), NOW());

INSERT INTO organization_tags (organization_id, tag_id) VALUES
('9e0f1a2b-3c4d-4e5f-0a1b-2c3d4e5f6a7b', 'e5f6a7b8-c9d0-4e5f-2a3b-4c5d6e7f8a9c'); -- Книжные магазины (уровень 3)

INSERT INTO organizations (id, name, building_id, created_at, updated_at) VALUES
('1a2b3c4d-5e6f-4a5b-2c3d-4e5f6a7b8c9d', 'Ресторан "Восточный экспресс"', '0d1e2f3a-4b5c-4d5e-1f2a-3b4c5d6e7f8a', NOW(), NOW());

INSERT INTO organization_phones (id, phone_number, organization_id, created_at, updated_at) VALUES
('2b3c4d5e-6f7a-4b5c-3d4e-5f6a7b8c9d0e', '+7 (495) 555-80-01', '1a2b3c4d-5e6f-4a5b-2c3d-4e5f6a7b8c9d', NOW(), NOW()),
('3c4d5e6f-7a8b-4c5d-4e5f-6a7b8c9d0e1f', '+7 (495) 555-80-02', '1a2b3c4d-5e6f-4a5b-2c3d-4e5f6a7b8c9d', NOW(), NOW());

INSERT INTO organization_tags (organization_id, tag_id) VALUES
('1a2b3c4d-5e6f-4a5b-2c3d-4e5f6a7b8c9d', 'b2c3d4e5-f6a7-4b5c-9d0e-1f2a3b4c5d6e'), -- Питание (уровень 1)
('1a2b3c4d-5e6f-4a5b-2c3d-4e5f6a7b8c9d', 'f0a1b2c3-d4e5-4f5a-7b8c-9d0e1f2a3b4c'); -- Азиатская кухня (уровень 3)
