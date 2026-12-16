# -*- coding: utf-8 -*-


Moto = env['venta.motos.moto']
Venta = env['venta.motos.venta']

Venta.search(['|', '|', ('name', '=like', 'VTA-%'), ('name', '=like', 'PRU-V-%'), ('name', '=like', 'PRA-%')]).unlink()
Moto.search(['|', '|', ('codigo', '=like', 'MOT-%'), ('codigo', '=like', 'PRU-%'), ('codigo', '=like', 'PRA-%')]).unlink()


MOTOS = [
    {'codigo': 'PRA-001', 'marca': 'Yamaha',        'modelo': 'XTZ 125',      'tipo': 'enduro',    'cilindrada': 125, 'anio': 2026, 'precio': 2850.00, 'stock': 12, 'estado': 'disponible'},
    {'codigo': 'PRA-002', 'marca': 'Honda',         'modelo': 'CB 190R',      'tipo': 'naked',     'cilindrada': 190, 'anio': 2026, 'precio': 3590.00, 'stock': 8,  'estado': 'disponible'},
    {'codigo': 'PRA-003', 'marca': 'Suzuki',        'modelo': 'Gixxer 150',   'tipo': 'naked',     'cilindrada': 150, 'anio': 2025, 'precio': 3200.00, 'stock': 10, 'estado': 'disponible'},
    {'codigo': 'PRA-004', 'marca': 'Yamaha',        'modelo': 'NMAX 155',     'tipo': 'scooter',   'cilindrada': 155, 'anio': 2026, 'precio': 4590.00, 'stock': 6,  'estado': 'disponible'},
    {'codigo': 'PRA-005', 'marca': 'Honda',         'modelo': 'Navi 110',     'tipo': 'scooter',   'cilindrada': 110, 'anio': 2026, 'precio': 1790.00, 'stock': 20, 'estado': 'disponible'},
    {'codigo': 'PRA-006', 'marca': 'Bajaj',         'modelo': 'Pulsar NS200', 'tipo': 'deportiva', 'cilindrada': 200, 'anio': 2025, 'precio': 3490.00, 'stock': 5,  'estado': 'disponible'},
    {'codigo': 'PRA-007', 'marca': 'KTM',           'modelo': 'Duke 390',     'tipo': 'naked',     'cilindrada': 390, 'anio': 2026, 'precio': 6990.00, 'stock': 3,  'estado': 'disponible'},
    {'codigo': 'PRA-008', 'marca': 'Kawasaki',      'modelo': 'Ninja 400',    'tipo': 'deportiva', 'cilindrada': 400, 'anio': 2025, 'precio': 7990.00, 'stock': 0,  'estado': 'agotada'},
    {'codigo': 'PRA-009', 'marca': 'Royal Enfield', 'modelo': 'Classic 350',  'tipo': 'cruiser',   'cilindrada': 350, 'anio': 2026, 'precio': 4890.00, 'stock': 4,  'estado': 'disponible'},
    {'codigo': 'PRA-010', 'marca': 'Honda',         'modelo': 'XR 150L',      'tipo': 'enduro',    'cilindrada': 150, 'anio': 2025, 'precio': 2790.00, 'stock': 9,  'estado': 'disponible'},
    {'codigo': 'PRA-011', 'marca': 'Suzuki',        'modelo': 'GN 125',       'tipo': 'trabajo',   'cilindrada': 125, 'anio': 2023, 'precio': 1650.00, 'stock': 0,  'estado': 'descontinuada'},
    {'codigo': 'PRA-012', 'marca': 'Yamaha',        'modelo': 'FZ 250',       'tipo': 'naked',     'cilindrada': 250, 'anio': 2026, 'precio': 4200.00, 'stock': 8,  'estado': 'disponible'},
    {'codigo': 'PRA-013', 'marca': 'Honda',         'modelo': 'XR 190',       'tipo': 'enduro',    'cilindrada': 190, 'anio': 2026, 'precio': 3800.00, 'stock': 5,  'estado': 'disponible'},
    {'codigo': 'PRA-014', 'marca': 'Suzuki',        'modelo': 'Gixxer 250',   'tipo': 'naked',     'cilindrada': 250, 'anio': 2025, 'precio': 4500.00, 'stock': 4,  'estado': 'disponible'},
    {'codigo': 'PRA-015', 'marca': 'KTM',           'modelo': 'Duke 200',     'tipo': 'deportiva', 'cilindrada': 200, 'anio': 2026, 'precio': 5200.00, 'stock': 3,  'estado': 'disponible'},
    {'codigo': 'PRA-016', 'marca': 'Honda',         'modelo': 'Navi 110',     'tipo': 'scooter',   'cilindrada': 110, 'anio': 2025, 'precio': 1800.00, 'stock': 10, 'estado': 'disponible'},
]

for datos in MOTOS:
    datos['name'] = f"{datos['marca']} {datos['modelo']}"

motos = {m.codigo: m for m in Moto.create(MOTOS)}
print(f"Motocicletas creadas: {len(motos)}")


VENTAS = [
    ('PRA-001', 'PRA-001', 'Juan Pérez',              '1712345678',    '2026-06-05', 1, 0,  'contado',       'entregada',  'Carlos Mena'),
    ('PRA-002', 'PRA-005', 'María Salazar',           '1723456789',    '2026-06-12', 1, 5,  'contado',       'entregada',  'Lucía Torres'),
    ('PRA-003', 'PRA-004', 'Pedro Andrade',           '1734567890',    '2026-06-20', 1, 0,  'credito',       'entregada',  'Andrés Paredes'),
    ('PRA-004', 'PRA-002', 'Sofía Vélez',             '1745678901',    '2026-07-03', 1, 3,  'transferencia', 'entregada',  'Carlos Mena'),
    ('PRA-005', 'PRA-005', 'Transportes Rápido S.A.', '1790012345001', '2026-07-10', 3, 10, 'transferencia', 'entregada',  'Lucía Torres'),
    ('PRA-006', 'PRA-007', 'Diego Cárdenas',          '1756789012',    '2026-07-18', 1, 0,  'credito',       'entregada',  'Andrés Paredes'),
    ('PRA-007', 'PRA-003', 'Valeria Ortiz',           '1767890123',    '2026-07-25', 1, 5,  'contado',       'entregada',  'Carlos Mena'),
    ('PRA-008', 'PRA-010', 'Luis Guamán',             '1778901234',    '2026-08-02', 2, 0,  'contado',       'entregada',  'Lucía Torres'),
    ('PRA-009', 'PRA-008', 'Camila Rojas',            '1789012345',    '2026-08-09', 1, 0,  'credito',       'entregada',  'Andrés Paredes'),
    ('PRA-010', 'PRA-006', 'Mateo Cevallos',          '1790123456',    '2026-08-16', 1, 4,  'contado',       'entregada',  'Carlos Mena'),
    ('PRA-011', 'PRA-001', 'Ana Chiriboga',           '1701234567',    '2026-08-23', 2, 5,  'transferencia', 'entregada',  'Lucía Torres'),
    ('PRA-012', 'PRA-009', 'Esteban Villacís',        '1712398765',    '2026-09-01', 1, 0,  'credito',       'entregada',  'Andrés Paredes'),
    ('PRA-013', 'PRA-004', 'Gabriela Mora',           '1723409876',    '2026-09-08', 1, 2,  'contado',       'entregada',  'Carlos Mena'),
    ('PRA-014', 'PRA-002', 'Fernando Iza',            '1734510987',    '2026-09-15', 1, 0,  'transferencia', 'cancelada',  'Lucía Torres'),
    ('PRA-015', 'PRA-005', 'Karla Benítez',           '1745621098',    '2026-09-22', 1, 0,  'contado',       'entregada',  'Lucía Torres'),
    ('PRA-016', 'PRA-007', 'Ricardo Lema',            '1756732109',    '2026-10-02', 1, 5,  'credito',       'entregada',  'Andrés Paredes'),
    ('PRA-017', 'PRA-003', 'Paola Yánez',             '1767843210',    '2026-10-10', 1, 0,  'contado',       'confirmada', 'Carlos Mena'),
    ('PRA-018', 'PRA-010', 'Cooperativa AgroSierra',  '1790056789001', '2026-10-18', 2, 8,  'transferencia', 'confirmada', 'Lucía Torres'),
    ('PRA-019', 'PRA-006', 'Jonathan Naranjo',        '1778954321',    '2026-10-27', 1, 0,  'credito',       'confirmada', 'Andrés Paredes'),
    ('PRA-020', 'PRA-001', 'Daniela Proaño',          '1789065432',    '2026-11-04', 1, 0,  'contado',       'confirmada', 'Carlos Mena'),
    ('PRA-021', 'PRA-004', 'Santiago Burbano',        '1790176543',    '2026-11-12', 1, 3,  'transferencia', 'borrador',   'Lucía Torres'),
    ('PRA-022', 'PRA-009', 'Mónica Terán',            '1701287654',    '2026-11-20', 1, 0,  'credito',       'borrador',   'Andrés Paredes'),
    ('PRA-023', 'PRA-005', 'Bryan Tapia',             '1712398760',    '2026-12-01', 2, 5,  'contado',       'borrador',   'Carlos Mena'),
    ('PRA-024', 'PRA-002', 'Elena Zambrano',          '1723409871',    '2026-12-10', 1, 0,  'contado',       'borrador',   'Lucía Torres'),
    ('PRA-025', 'PRA-012', 'Alison Bermeo',           '1753646247',    '2026-12-16', 1, 5,  'contado',       'entregada',  'Carlos Mena'),
    ('PRA-026', 'PRA-013', 'Sofia Carson',            '1753646248',    '2026-12-16', 1, 0,  'transferencia', 'confirmada', 'Lucia Torres'),
    ('PRA-027', 'PRA-014', 'Elizabeth Garcia',        '1753646249',    '2026-12-16', 2, 10, 'credito',       'entregada',  'Carlos Mena'),
    ('PRA-028', 'PRA-015', 'Elena Sol',               '1753646251',    '2026-12-16', 1, 0,  'contado',       'borrador',   'Lucia Torres'),
    ('PRA-029', 'PRA-016', 'Fabio Cruz',              '1753646252',    '2026-12-16', 1, 5,  'transferencia', 'entregada',  'Carlos Mena'),
]

valores_ventas = []
for num, cod_moto, cliente, cedula, fecha, cant, desc, pago, estado, vendedor in VENTAS:
    moto = motos[cod_moto]
    valores_ventas.append({
        'name': num,
        'moto_id': moto.id,
        'cliente': cliente,
        'cedula': cedula,
        'fecha_venta': fecha,
        'cantidad': cant,
        'precio_unitario': moto.precio,
        'descuento': desc,
        'forma_pago': pago,
        'estado': estado,
        'vendedor': vendedor,
    })

ventas = Venta.create(valores_ventas)
print(f"Ventas creadas: {len(ventas)}")

env.cr.commit()

print()
print("Total motocicletas en la base:", Moto.search_count([]))
print("Total ventas en la base:      ", Venta.search_count([]))