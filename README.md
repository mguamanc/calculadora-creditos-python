# Calculadora de créditos bancarios en Python

Proyecto educativo de Moisés Guamán Cazho para practicar Python y matemáticas financieras.

## Funciones
- Calcula la cuota mensual de un préstamo con amortización francesa.
- Genera una tabla de pagos con interés, amortización y saldo.
- Permite tasas de interés de 0 %.

## Cómo ejecutar
Requiere Python 3.10 o posterior. No necesita bibliotecas externas.

```bash
python calculadora.py
```

## Ejemplo
Monto: 1000 USD; tasa nominal anual: 12 %; plazo: 12 meses.
Cuota mensual aproximada: **88,85 USD**.

## Aviso
Es un simulador educativo. Usa una tasa nominal anual dividida entre 12, pagos mensuales y redondeo a centavos. No incluye seguros, comisiones, impuestos ni condiciones reales de una institución financiera. La última cuota se ajusta por redondeo.

## Próximas mejoras
- Exportación CSV.
- Interfaz web.
- Pruebas automatizadas.
