# Cómo avanza cada trámite

**Revisado:** 29 de diciembre de 2026. Son procedimientos en curso: ninguno es una condena.

## Próximas fechas

| Fecha | Qué pasa |
|---|---|
| 04-01-2027 | La empresa debe entregar a la SMA el primer informe semanal, el estado de sus medidas y el estudio hidrogeológico |
| 15-01-2027 | Termina la paralización, salvo que se renueve |
| 20-01-2027 | Vence el plazo para los descargos (cálculo nuestro: 22 días hábiles desde el 17-12) |

## Estado

| N° | Trámite | Organismo | Estado | Último movimiento | Respaldo |
|---|---|---|---|---|---|
| T-01 | [Sanción de la SMA por los vertimientos (D-310-2026)](https://snifa.sma.gob.cl/Sancionatorio/Ficha/4797) | SMA | En curso | 28-12-2026: La fiscal instructora pide nuevas medidas de control y monitoreo | Oficial |
| T-02 | [Paralización de la faena (MP-018-2026)](https://snifa.sma.gob.cl/MedidaProvisional/Ficha/538) | SMA | Vigente | 28-12-2026: La Resolución 3562 la renueva y ordena nuevas medidas | Oficial |
| T-03 | [Medidas urgentes y reportes diarios (MP-016-2026)](https://snifa.sma.gob.cl/MedidaProvisional/Ficha/536) | SMA | Por confirmar si sigue vigente | 28-12-2026: La SMA notifica la Resolución 3563, cuyo archivo se titula «Término vigencia MUT» | Oficial |
| T-04 | [Autorización judicial de la paralización (S-87-2026)](https://tribunalambiental.cl/tribunal-renovo-hasta-el-15-de-enero-de-2027-la-paralizacion-de-los-bronces/) | Segundo Tribunal Ambiental | Autorizada | 26-12-2026: Autoriza renovar por 18 días; la SMA había pedido 30 | Oficial |
| T-05 | [Demanda del CDE por daño ambiental (D-100-2026)](https://tribunalambiental.cl/tribunal-decreta-de-oficio-medidas-cautelares-tras-vertimientos-de-minera-los-bronces/) | Segundo Tribunal Ambiental | En curso, con medidas cautelares | 24-12-2026: El Tribunal ordena catastro, monitoreo, alerta y resguardo de fauna | Oficial |
| T-06 | [Querella del CDE por afectación grave del medio ambiente](https://www.cde.cl/cde-presenta-querella-criminal-contra-gerentes-de-anglo-american-sur-por-el-delito-de-afectacion-grave-del-medio-ambiente/) | 4° Juzgado de Garantía de Santiago | Presentada | 22-12-2026: El CDE informa que presentó la querella | Oficial |
| T-07 | [Investigación penal](https://www.biobiochile.cl/noticias/nacional/region-metropolitana/2026/12/23/ceo-de-anglo-american-llega-a-fiscalia-oriente-para-declarar-como-imputado-por-desastre-en-los-bronces.shtml) | Fiscalía Oriente | En curso | 23-12-2026: El director ejecutivo global de la empresa declara como imputado | Prensa |
| T-08 | [Clausura temporal de la función productiva](https://www.sernageomin.cl/sernageomin-dispone-clausura-temporal-de-la-funcion-productiva-de-los-bronces-tras-incumplimientos-de-anglo-american/) | Sernageomin | Vigente | 24-12-2026: Sernageomin informa la medida por incumplimiento de exigencias | Oficial |
| T-09 | [Investigación especial sobre la fiscalización del Estado](https://www.meganoticias.cl/nacional/539201-contraloria-investiga-fiscalizacion-descargas-mina-los-bronces-rio-mapocho-21-12-2026.html) | Contraloría | En curso | 21-12-2026: Informa al Congreso que revisará también una alerta de mayo de 2025 | Prensa |
| T-10 | [Comisión especial investigadora](https://www.biobiochile.cl/noticias/nacional/chile/2026/12/21/camara-aprueba-por-unanimidad-crear-comision-investigadora-por-derrames-toxicos-de-los-bronces.shtml) | Cámara de Diputadas y Diputados | Aprobada | 21-12-2026: La Cámara la aprueba por unanimidad | Prensa |
| T-11 | [Alerta sanitaria en la Región Metropolitana](https://www.minsal.cl/comunicado-de-prensa-como-ministerio-de-salud-hemos-decidido-decretar-alerta-sanitaria-en-la-region-metropolitana/) | Minsal | Anunciada; falta el decreto | 19-12-2026: El Minsal comunica la decisión | Oficial |
| T-12 | [Sumarios sanitarios](https://www.gob.cl/reportemapocho/) | SEREMI de Salud Metropolitana | En curso | 29-12-2026: El Reporte Mapocho informa tres sumarios | Oficial |
| T-13 | [Emergencia agrícola](https://radiolasenal.cl/gobierno-decreto-emergencia-agricola-en-la-region-metropolitana-por-contaminacion-del-rio-mapocho/) | Ministerio de Agricultura | Decretada, según la prensa | 20-12-2026: Alcanza a la Región Metropolitana | Prensa |
| T-14 | [Sanción anterior: drenajes ácidos del depósito Donoso y otros cargos (D-305-2024)](https://snifa.sma.gob.cl/Sancionatorio/Ficha/3981) | SMA | En curso | 18-12-2026: La empresa presenta un programa de cumplimiento refundido | Oficial |

## Archivos

- [tramites.csv](tramites.csv): el detalle, con próximos hitos y notas.
- [bitacora.csv](bitacora.csv): qué pasó en cada fecha, con su documento.
- [solicitudes.csv](solicitudes.csv): las solicitudes de información que presente la fundación. Está vacío: todavía no hay ninguna.

## Cómo se actualiza

`python3 herramientas/seguir_sma.py` compara los expedientes de la SMA con el catálogo y muestra los documentos nuevos. Los demás trámites se revisan a mano. Cada cambio se anota en la bitácora con su enlace.
