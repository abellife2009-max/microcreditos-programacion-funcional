from dataclasses import dataclass


# Datos: una solicitud y su dictamen son inmutables.
@dataclass(frozen=True)
class SolicitudEvaluacion:
    cedula: str
    ingresos: float
    deudas: float
    es_socio_vip: bool
    monto: float
    plazo_meses: int
    score: int
    fecha: str


@dataclass(frozen=True)
class DictamenCredito:
    cedula: str
    aprobado: bool
    cuota_mensual: float
    tasa_aplicada: float
    fecha: str


# Cálculos: solo dependen de los valores recibidos.
def capacidad_pago(ingresos: float, deudas: float) -> float:
    return (ingresos - deudas) * 0.40


def cuota(monto: float, meses: int, tasa: float) -> float:
    return (monto / meses) * (1 + tasa)


def evaluar(s: SolicitudEvaluacion) -> DictamenCredito:
    estimada = cuota(s.monto, s.plazo_meses, 0.12)
    aprobado = s.score >= 650 and estimada <= capacidad_pago(s.ingresos, s.deudas)
    tasa = 0.09 if aprobado and s.es_socio_vip else 0.12
    return DictamenCredito(s.cedula, aprobado, round(cuota(s.monto, s.plazo_meses, tasa), 2),
                           tasa, s.fecha)


# Acciones: leer el estado, evaluar y registrar el resultado.
@dataclass(frozen=True)
class Cliente:
    nombre: str
    ingresos: float
    deudas: float
    es_socio_vip: bool


DB_CLIENTES: dict[str, Cliente] = {
    "0912345678": Cliente("Ana Torres", 1200.0, 300.0, True),
    "0987654321": Cliente("Carlos Ruiz", 650.0, 400.0, False),
}
HISTORIAL_AUDITORIA: list[DictamenCredito] = []


def consultar_api_buro(cedula: str) -> int:
    from random import choice

    return choice([580, 720, 810])


def ejecutar_flujo_credito(cedula: str, monto_solicitado: float, plazo_meses: int) -> DictamenCredito:
    from datetime import date

    cliente = DB_CLIENTES.get(cedula)
    if cliente is None:
        raise ValueError("Cliente no encontrado")
    score = consultar_api_buro(cedula)
    fecha = date.today().isoformat()
    solicitud = SolicitudEvaluacion(cedula, cliente.ingresos, cliente.deudas,
                                    cliente.es_socio_vip, monto_solicitado, plazo_meses,
                                    score, fecha)
    dictamen = evaluar(solicitud)
    HISTORIAL_AUDITORIA.append(dictamen)
    print(f"[LOG {fecha}] Solicitud procesada para {cliente.nombre}: {dictamen.aprobado}")
    return dictamen
