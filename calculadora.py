"""Simulador educativo de créditos con amortización francesa."""
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

CENT = Decimal('0.01')


def cuota_mensual(capital: Decimal, tasa_anual: Decimal, meses: int) -> Decimal:
    """Calcula la cuota fija usando tasa nominal anual dividida para 12."""
    if capital <= 0 or tasa_anual < 0 or meses <= 0:
        raise ValueError('Capital y plazo deben ser positivos; tasa no negativa.')
    tasa = tasa_anual / Decimal('1200')
    if tasa == 0:
        return (capital / meses).quantize(CENT, rounding=ROUND_HALF_UP)
    factor = (1 + tasa) ** meses
    return (capital * tasa * factor / (factor - 1)).quantize(CENT, rounding=ROUND_HALF_UP)


def tabla_amortizacion(capital: Decimal, tasa_anual: Decimal, meses: int):
    cuota = cuota_mensual(capital, tasa_anual, meses)
    saldo = capital.quantize(CENT, rounding=ROUND_HALF_UP)
    tasa = tasa_anual / Decimal('1200')
    filas = []
    for numero in range(1, meses + 1):
        interes = (saldo * tasa).quantize(CENT, rounding=ROUND_HALF_UP)
        abono = cuota - interes
        if numero == meses or abono > saldo:
            abono = saldo
        pago = abono + interes
        saldo = (saldo - abono).quantize(CENT, rounding=ROUND_HALF_UP)
        filas.append((numero, pago, interes, abono, saldo))
    return filas


def leer_decimal(mensaje):
    try:
        return Decimal(input(mensaje).strip().replace(',', '.'))
    except InvalidOperation as exc:
        raise ValueError('Introduce un número válido.') from exc


def main():
    print('SIMULADOR EDUCATIVO DE CRÉDITOS')
    try:
        capital = leer_decimal('Monto del préstamo (USD): ')
        tasa = leer_decimal('Tasa nominal anual (%): ')
        meses = int(input('Plazo (meses): ').strip())
        filas = tabla_amortizacion(capital, tasa, meses)
        print(f'\nCuota mensual aproximada: ${cuota_mensual(capital, tasa, meses):,.2f}')
        print('Mes | Pago | Interés | Capital | Saldo')
        for n, pago, interes, abono, saldo in filas:
            print(f'{n:>3} | {pago:>9.2f} | {interes:>8.2f} | {abono:>9.2f} | {saldo:>9.2f}')
        print(f'Intereses totales aproximados: ${sum((f[2] for f in filas), Decimal(0)):,.2f}')
    except (ValueError, OverflowError) as error:
        print(f'Error: {error}')


if __name__ == '__main__':
    main()
