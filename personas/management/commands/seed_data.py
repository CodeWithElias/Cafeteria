"""
Comando para poblar datos de prueba en el sistema de cafeteria.
Uso: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import date, timedelta
import random

from personas.models import (
    Turno, EstadoCivil, Nacionalidad, Estado, TipoContacto,
    Salario, Empleado, Login, Cliente
)
from categoria.models import CategoriaProducto
from menu.models import Producto
from operaciones.models import Pedido, PedidoDetalle, NotaVenta, EstadoPedidoEnum, MetodoPagoEnum
from auditoria.models import Bitacora
from decimal import Decimal


class Command(BaseCommand):
    help = 'Puebla la base de datos con datos de prueba para testing visual'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.NOTICE('🚀 Poblando datos de prueba...'))

        # 1. TURNOS (20)
        turnos_data = [
            'Mañana', 'Tarde', 'Noche', 'Rotativo', 'Fin de Semana',
            'Medio Tiempo Mañana', 'Medio Tiempo Tarde', 'Turno A', 'Turno B', 'Turno C',
            'Guardia Diurna', 'Guardia Nocturna', 'Turno Especial', 'Temporada Alta', 'Temporada Baja',
            'Feriado', 'Día Completo', 'Medio Día', 'Flexible', 'Remoto'
        ]
        turnos = []
        for i, desc in enumerate(turnos_data, 1):
            t, _ = Turno.objects.get_or_create(id_turno=i, defaults={'descripcion': desc})
            turnos.append(t)
        self.stdout.write(self.style.SUCCESS(f'  ✅ {len(turnos)} Turnos creados'))

        # 2. ESTADOS CIVILES (20)
        estados_civiles_data = [
            'Soltero/a', 'Casado/a', 'Divorciado/a', 'Viudo/a', 'Unión Libre',
            'Separado/a', 'Comprometido/a', 'Anulado/a', 'Poliamoroso', 'Monógamo',
            'En relación', 'Es complicado', 'No especificado', 'Otro', 'Preferido no decir',
            'Pareja de hecho', 'Matrimonio igualitario', 'Matrimonio civil', 'Matrimonio religioso', 'Concubinato'
        ]
        estados_civiles = []
        for i, desc in enumerate(estados_civiles_data, 1):
            ec, _ = EstadoCivil.objects.get_or_create(id_estado_civil=i, defaults={'descripcion': desc})
            estados_civiles.append(ec)
        self.stdout.write(self.style.SUCCESS(f'  ✅ {len(estados_civiles)} Estados Civiles creados'))

        # 3. NACIONALIDADES (20)
        nacionalidades_data = [
            'Boliviana', 'Argentina', 'Peruana', 'Chilena', 'Brasileña',
            'Colombiana', 'Ecuatoriana', 'Paraguaya', 'Uruguaya', 'Venezolana',
            'Mexicana', 'Española', 'Estadounidense', 'Canadiense', 'Francesa',
            'Italiana', 'Alemana', 'China', 'Japonesa', 'Coreana'
        ]
        nacionalidades = []
        for i, desc in enumerate(nacionalidades_data, 1):
            n, _ = Nacionalidad.objects.get_or_create(id_nacionalidad=i, defaults={'descripcion': desc})
            nacionalidades.append(n)
        self.stdout.write(self.style.SUCCESS(f'  ✅ {len(nacionalidades)} Nacionalidades creadas'))

        # 4. ESTADOS (20)
        estados_data = [
            'Activo', 'Inactivo', 'Suspendido', 'Vacaciones', 'Licencia',
            'En capacitación', 'Enfermo', 'Ausente', 'Jubilado', 'Despedido',
            'En proceso', 'Temporal', 'Indefinido', 'Prácticas', 'Reincorporado',
            'Traslado', 'Destacado', 'Comisión', 'Reserva', 'Baja voluntaria'
        ]
        estados = []
        for i, desc in enumerate(estados_data, 1):
            e, _ = Estado.objects.get_or_create(id_estado=i, defaults={'descripcion': desc})
            estados.append(e)
        self.stdout.write(self.style.SUCCESS(f'  ✅ {len(estados)} Estados creados'))

        # 5. TIPOS DE CONTACTO (20)
        tipos_contacto_data = [
            'Familiar', 'Amigo', 'Pareja', 'Vecino', 'Compañero trabajo',
            'Emergencia', 'Médico', 'Abogado', 'Pariente cercano', 'Pariente lejano',
            'Representante legal', 'Tutor', 'Apoderado', 'Referencia personal', 'Referencia laboral',
            'Contacto alternativo', 'Teléfono trabajo', 'Teléfono casa', 'Celular alternativo', 'Correo alternativo'
        ]
        tipos_contacto = []
        for i, desc in enumerate(tipos_contacto_data, 1):
            tc, _ = TipoContacto.objects.get_or_create(id_tipo_contacto=i, defaults={'descripcion': desc})
            tipos_contacto.append(tc)
        self.stdout.write(self.style.SUCCESS(f'  ✅ {len(tipos_contacto)} Tipos de Contacto creados'))

        # 6. SALARIOS (20)
        salarios_data = [
            ('Salario Base', Decimal('2500.00')), ('Salario Intermedio', Decimal('3500.00')),
            ('Salario Senior', Decimal('5000.00')), ('Salario Gerente', Decimal('8000.00')),
            ('Salario Director', Decimal('12000.00')), ('Salario Pasante', Decimal('1500.00')),
            ('Salario Temporal', Decimal('1800.00')), ('Salario Medio Tiempo', Decimal('2000.00')),
            ('Salario Por Hora', Decimal('25.00')), ('Salario Comisión', Decimal('3000.00')),
            ('Salario Base + Bonos', Decimal('4000.00')), ('Salario Ejecutivo', Decimal('10000.00')),
            ('Salario Especialista', Decimal('6000.00')), ('Salario Soporte', Decimal('2800.00')),
            ('Salario Administrativo', Decimal('3200.00')), ('Salario Operativo', Decimal('2200.00')),
            ('Salario Técnico', Decimal('3800.00')), ('Salario Consultor', Decimal('7000.00')),
            ('Salario Freelance', Decimal('4500.00')), ('Salario Beca', Decimal('1200.00')),
        ]
        salarios = []
        for i, (desc, monto) in enumerate(salarios_data, 1):
            s, _ = Salario.objects.get_or_create(id_salario=i, defaults={'descripcion': desc, 'monto': monto})
            salarios.append(s)
        self.stdout.write(self.style.SUCCESS(f'  ✅ {len(salarios)} Salarios creados'))

        # 7. EMPLEADOS (20)
        empleados_data = [
            ('Juan Pérez', '1234567', 'juan@cafeteria.com', False, False),
            ('María López', '7654321', 'maria@cafeteria.com', False, True),
            ('Carlos Gutiérrez', '9876543', 'carlos@cafeteria.com', False, False),
            ('Ana Rodríguez', '4567890', 'ana@cafeteria.com', False, False),
            ('Pedro Sánchez', '1122334', 'pedro@cafeteria.com', False, False),
            ('Lucía Fernández', '5566778', 'lucia@cafeteria.com', True, False),
            ('Roberto Díaz', '9988776', 'roberto@cafeteria.com', False, False),
            ('Elena Martínez', '3344556', 'elena@cafeteria.com', False, False),
            ('Miguel Torres', '7788990', 'miguel@cafeteria.com', False, False),
            ('Sofía Ramírez', '2233445', 'sofia@cafeteria.com', False, True),
            ('Diego Herrera', '6677881', 'diego@cafeteria.com', False, False),
            ('Valentina Castro', '4455667', 'valentina@cafeteria.com', False, False),
            ('Andrés Morales', '8899002', 'andres@cafeteria.com', False, False),
            ('Camila Vargas', '1231234', 'camila@cafeteria.com', False, False),
            ('Javier Flores', '5675678', 'javier@cafeteria.com', False, True),
            ('Isabella Reyes', '9090123', 'isabella@cafeteria.com', False, False),
            ('Mateo Aguilar', '3213214', 'mateo@cafeteria.com', False, False),
            ('Mariana Ortega', '6546547', 'mariana@cafeteria.com', False, False),
            ('Daniel Silva', '7897890', 'daniel@cafeteria.com', False, False),
            ('Paula Ruiz', '1471472', 'paula@cafeteria.com', True, False),
        ]
        empleados = []
        for i, (nombre, ci, email, es_admin, es_encargado) in enumerate(empleados_data, 1):
            emp, creado = Empleado.objects.get_or_create(
                ci=ci,
                defaults={
                    'id_empleado': i, 'nombre_empleado': nombre, 'email': email,
                    'direccion': f'Calle {random.randint(1, 999)} #{random.randint(1, 99)}',
                    'fecha_ingreso': date(2020 + random.randint(0, 5), random.randint(1, 12), random.randint(1, 28)),
                    'id_turno': random.choice(turnos), 'id_estado_civil': random.choice(estados_civiles),
                    'id_nacionalidad': random.choice(nacionalidades),
                    'id_estado': estados[0] if random.random() > 0.1 else random.choice(estados),
                    'id_tipo_contacto': random.choice(tipos_contacto), 'id_salario': random.choice(salarios),
                    'pribilegios_como_adm': es_admin, 'encargado': es_encargado,
                }
            )
            empleados.append(emp)
        self.stdout.write(self.style.SUCCESS(f'  ✅ {len(empleados)} Empleados creados'))

        # 8. LOGINS (20)
        passwords = ['123456', 'password', 'admin123', 'cafeteria2024', 'empleado1']
        logins = []
        for i, emp in enumerate(empleados, 1):
            login, creado = Login.objects.get_or_create(
                id_empleado=emp,
                defaults={
                    'id_login': i, 'nombre': emp.nombre_empleado,
                    'email': emp.email, 'password_hash': random.choice(passwords), 'estado': True,
                }
            )
            logins.append(login)
        self.stdout.write(self.style.SUCCESS(f'  ✅ {len(logins)} Logins creados'))

        # 9. CLIENTES (20)
        clientes_nombres = [
            ('Juan Carlos Mendoza', '1111111'), ('Ana María Quispe', '2222222'),
            ('Pedro Gómez Luna', '3333333'), ('Laura Castillo Vega', '4444444'),
            ('Diego Armando Rojas', '5555555'), ('Carmen Rosa Flores', '6666666'),
            ('José Antonio Lima', '7777777'), ('Patricia Elena Soto', '8888888'),
            ('Fernando Alberto Ruiz', '9999999'), ('Gabriela Isabel Díaz', '1010101'),
            ('Ricardo Andrés Pérez', '1212121'), ('Daniela Fernanda López', '1313131'),
            ('Hugo Alejandro Castro', '1414141'), ('María José Morales', '1515151'),
            ('Luis Enrique Vargas', '1616161'), ('Valeria Nicole Torres', '1717171'),
            ('Sergio David Aguilar', '1818181'), ('Natalia Belén Ortega', '1919191'),
            ('Emilio Javier Silva', '2020202'), ('Camila Andrea Reyes', '2121212'),
        ]
        clientes = []
        for i, (nombre, ci) in enumerate(clientes_nombres, 1):
            cli, _ = Cliente.objects.get_or_create(ci_o_nit=ci, defaults={'id_cliente': i, 'nombre': nombre})
            clientes.append(cli)
        self.stdout.write(self.style.SUCCESS(f'  ✅ {len(clientes)} Clientes creados'))

        # 10. CATEGORÍAS (20)
        categorias_data = [
            ('Bebidas Calientes', 'Cafés, tés y bebidas calientes'),
            ('Bebidas Frías', 'Refrescos, jugos y bebidas frías'),
            ('Postres', 'Pasteles, tartas y postres dulces'),
            ('Snacks', 'Bocadillos y comidas ligeras'),
            ('Desayunos', 'Opciones para el desayuno completo'),
            ('Almuerzos', 'Platos principales del mediodía'),
            ('Cenas', 'Opciones ligeras para la cena'),
            ('Panadería', 'Panes, croissants y bollería'),
            ('Helados', 'Helados artesanales y sorbetes'),
            ('Ensaladas', 'Ensaladas frescas y saludables'),
            ('Sopas', 'Sopas y cremas calientes'),
            ('Sándwiches', 'Sándwiches fríos y calientes'),
            ('Wraps', 'Wraps y rollitos variados'),
            ('Batidos', 'Batidos de frutas y proteínas'),
            ('Cervezas', 'Cervezas artesanales y de importación'),
            ('Vinos', 'Vinos nacionales e importados'),
            ('Cócteles', 'Cócteles con y sin alcohol'),
            ('Menú Infantil', 'Opciones especiales para niños'),
            ('Productos Sin Gluten', 'Opciones para celíacos'),
            ('Productos Veganos', 'Opciones 100% vegetales'),
        ]
        categorias = []
        for i, (nombre, desc) in enumerate(categorias_data, 1):
            cat, _ = CategoriaProducto.objects.get_or_create(id_categoria=i, defaults={'nombre': nombre, 'descripcion': desc})
            categorias.append(cat)
        self.stdout.write(self.style.SUCCESS(f'  ✅ {len(categorias)} Categorías creadas'))

        # 11. PRODUCTOS (20)
        productos_data = [
            (categorias[0], 'Café Americano', 'Café negro fuerte', Decimal('15.00')),
            (categorias[0], 'Cappuccino', 'Café con espuma de leche', Decimal('22.00')),
            (categorias[0], 'Latte', 'Café con leche vaporizada', Decimal('20.00')),
            (categorias[0], 'Mocca', 'Café con chocolate', Decimal('25.00')),
            (categorias[0], 'Té Chai', 'Té especiado con leche', Decimal('18.00')),
            (categorias[1], 'Frappé de Café', 'Café helado batido', Decimal('28.00')),
            (categorias[1], 'Té Helado', 'Té frío con limón', Decimal('16.00')),
            (categorias[2], 'Cheesecake', 'Tarta de queso', Decimal('30.00')),
            (categorias[2], 'Brownie', 'Brownie de chocolate', Decimal('18.00')),
            (categorias[2], 'Tiramisú', 'Postre italiano clásico', Decimal('32.00')),
            (categorias[3], 'Sándwich de Pollo', 'Sándwich con pollo a la plancha', Decimal('25.00')),
            (categorias[3], 'Croissant', 'Panecillo francés', Decimal('12.00')),
            (categorias[4], 'Desayuno Americano', 'Huevos, tocino y pan tostado', Decimal('35.00')),
            (categorias[4], 'Panqueques', 'Panqueques con miel y frutas', Decimal('28.00')),
            (categorias[5], 'Pollo a la Plancha', 'Con ensalada y arroz', Decimal('40.00')),
            (categorias[6], 'Sopa de Verduras', 'Sopa ligera de verduras', Decimal('18.00')),
            (categorias[7], 'Baguette Francesa', 'Pan crujiente estilo francés', Decimal('10.00')),
            (categorias[8], 'Helado de Vainilla', 'Helado artesanal de vainilla', Decimal('15.00')),
            (categorias[9], 'Ensalada César', 'Lechuga, crutones y aderezo', Decimal('28.00')),
            (categorias[10], 'Sopa de Tomate', 'Sopa cremosa de tomate', Decimal('20.00')),
        ]
        productos = []
        for i, (cat, nombre, desc, precio) in enumerate(productos_data, 1):
            prod, _ = Producto.objects.get_or_create(
                nombre=nombre,
                defaults={'id_producto': i, 'id_categoria': cat, 'descripcion': desc, 'precio': precio, 'disponible': True}
            )
            productos.append(prod)
        self.stdout.write(self.style.SUCCESS(f'  ✅ {len(productos)} Productos creados'))

        # 12. PEDIDOS (20)
        estados_pedido = [e[0] for e in EstadoPedidoEnum.choices]
        pedidos = []
        for i in range(1, 21):
            ped, _ = Pedido.objects.get_or_create(
                id_pedido=i,
                defaults={
                    'id_cliente': random.choice(clientes), 'id_empleado': random.choice(empleados),
                    'fecha': timezone.now() - timedelta(days=random.randint(0, 30), hours=random.randint(0, 23)),
                    'estado': random.choice(estados_pedido), 'total': Decimal(str(random.randint(20, 500))),
                }
            )
            pedidos.append(ped)
        self.stdout.write(self.style.SUCCESS(f'  ✅ {len(pedidos)} Pedidos creados'))

        # 13. DETALLES DE PEDIDO (20)
        detalles = []
        for i in range(1, 21):
            producto = random.choice(productos)
            cantidad = random.randint(1, 5)
            det, _ = PedidoDetalle.objects.get_or_create(
                id_detalle=i,
                defaults={
                    'id_pedido': random.choice(pedidos), 'id_producto': producto,
                    'cantidad': cantidad, 'precio_unitario': producto.precio,
                    'subtotal': producto.precio * cantidad,
                }
            )
            detalles.append(det)
        self.stdout.write(self.style.SUCCESS(f'  ✅ {len(detalles)} Detalles de Pedido creados'))

        # 14. NOTAS DE VENTA (20)
        metodos_pago = [m[0] for m in MetodoPagoEnum.choices]
        notas = []
        for i in range(1, 21):
            pedido = random.choice(pedidos)
            nota, _ = NotaVenta.objects.get_or_create(
                id_nota=i,
                defaults={
                    'id_pedido': pedido, 'id_cliente': pedido.id_cliente,
                    'id_empleado': random.choice(empleados), 'fecha': date.today() - timedelta(days=random.randint(0, 30)),
                    'nit': str(random.randint(1000000, 9999999)), 'razon_social': f'Cliente {i} S.R.L.',
                    'total': Decimal(str(random.randint(20, 500))), 'metodo_pago': random.choice(metodos_pago),
                }
            )
            notas.append(nota)
        self.stdout.write(self.style.SUCCESS(f'  ✅ {len(notas)} Notas de Venta creadas'))

        # 15. BITÁCORAS (20)
        acciones = [
            'Inicio de sesión', 'Cierre de sesión', 'Creación de pedido',
            'Actualización de pedido', 'Eliminación de producto', 'Creación de cliente',
            'Actualización de cliente', 'Generación de nota de venta', 'Cambio de contraseña',
            'Acceso al panel admin', 'Consulta de reportes', 'Exportación de datos',
            'Modificación de inventario', 'Ajuste de precios', 'Revisión de stock',
            'Cierre de caja', 'Apertura de caja', 'Registro de gastos',
            'Cancelación de pedido', 'Reembolso procesado',
        ]
        bitacoras = []
        for i in range(1, 21):
            login = random.choice(logins)
            emp = login.id_empleado
            accion = random.choice(acciones)
            bit, _ = Bitacora.objects.get_or_create(
                id_bitacora=i,
                defaults={
                    'id_login': login, 'id_empleado': emp,
                    'fecha': timezone.now() - timedelta(days=random.randint(0, 30)),
                    'accion': accion,
                    'detalle': f'{accion} realizada por {emp.nombre_empleado}',
                }
            )
            bitacoras.append(bit)
        self.stdout.write(self.style.SUCCESS(f'  ✅ {len(bitacoras)} Bitácoras creadas'))

        # 16. SUPERUSUARIO DJANGO
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin', email='admin@cafeteria.com',
                password='admin123', first_name='Administrador'
            )
            self.stdout.write(self.style.SUCCESS('  ✅ Superusuario creado: admin@cafeteria.com / admin123'))
        else:
            self.stdout.write(self.style.WARNING('  ⚠️  Superusuario admin ya existe'))

        self.stdout.write(self.style.SUCCESS('\n🎉 Datos de prueba cargados exitosamente!'))
        self.stdout.write(self.style.NOTICE('\n--- CREDENCIALES DE ACCESO ---'))
        self.stdout.write('  Empleado:   juan@cafeteria.com / 123456')
        self.stdout.write('  Encargado:  maria@cafeteria.com / 123456')
        self.stdout.write('  Admin:      admin@cafeteria.com / admin123')
        self.stdout.write(self.style.NOTICE('--------------------------------'))
