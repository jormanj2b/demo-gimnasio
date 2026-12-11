# FORJA Training Club — demo v4

Sitio estático bilingüe (ES/EN) de JB Studios. v4 (dic 2026): fondo negro, acento ámbar, Inter local (SIL OFL), hero en tarjeta redondeada, carril de programas con fotos, agenda con lista de días y formulario con validación tipada (nombre solo letras, teléfono solo números). Las páginas HTML se generan con build-src/build.py (python3 build-src/build.py); las fotos de programas son de Unsplash (licencia Unsplash).

- Web comercial, horarios filtrables con reserva/cancelación, planes, recomendador basado en reglas.
- Portal de socio y panel administrativo públicos, exclusivamente con datos ficticios. Aforo editable, estados de socios, registro de entradas simulado, CSV y restablecimiento.
- Estado compartido entre páginas/idiomas mediante localStorage: forja-demo-v3. No introduce datos personales ni envía reservas a un servidor. No hay cobros, autenticación, backend, IA externa o CAPTCHA: no hay endpoint público de escritura. El banner de cookies conserva la configuración independiente.
- Para producción: implementar Supabase Auth/RLS, validación en servidor, control transaccional de aforo, CAPTCHA/rate limit para formularios, roles y auditoría; integrar IA y automatizaciones solo con autorización y presupuesto.

Pruebas manuales: abrir ambas versiones, elegir clase, comprobar portal, cancelar, modificar aforo/estado de socio desde gestión, exportar CSV, probar restablecimiento, navegación por teclado y reducción de movimiento. Los gráficos, precios y perfiles son ficticios. No usar para un gimnasio real sin backend y revisión de seguridad.
