"""
"Hello world" para o UFactory Lite 6.

O que faz:
  1. Liga-se ao braço e limpa erros.
  2. Se estiver baixo, sobe primeiro (para não arrastar nada pela mesa).
  3. Vai para uma POSIÇÃO SEGURA fixa (no meio do espaço, ponta para baixo).
  4. Desenha um quadrado pequeno no ar (100 x 100 mm) à volta desse ponto.
  5. Faz um "aceno" a rodar o pulso (junta 6).
  6. Volta à posição segura.

Correr:  python hello_lite6.py
Antes:   pip install xarm-python-sdk
"""

from xarm.wrapper import XArmAPI

IP = '192.168.1.189'        # IP do braço
SPEED = 50                  # mm/s (devagar; podes subir depois de testar)
ANG_SPEED = 30              # graus/s para o aceno

# Posição segura: 250 mm à frente, centrado, 250 mm de altura, ponta para baixo
SAFE = dict(x=250, y=0, z=250, roll=180, pitch=0, yaw=0)
LADO = 50                   # meio lado do quadrado (quadrado de 100 x 100 mm)
Z_MIN_SEGURO = 200          # abaixo disto, sobe antes de se mexer


def check(code, passo):
    """Para tudo se algum comando der erro."""
    if code != 0:
        raise RuntimeError(f'Erro no passo "{passo}" (código {code}). '
                           f'Vê o Studio, faz Clear Error e tenta outra vez.')


arm = XArmAPI(IP)
try:
    # 1) preparar
    arm.clean_error()
    arm.clean_warn()
    arm.motion_enable(enable=True)
    arm.set_mode(0)
    arm.set_state(0)

    # 2) se estiver baixo, sobe na vertical primeiro
    code, pos = arm.get_position()
    check(code, 'ler posição')
    print('Posição atual:', [round(v, 1) for v in pos])
    if pos[2] < Z_MIN_SEGURO:
        check(arm.set_position(z=Z_MIN_SEGURO, speed=SPEED, wait=True), 'subir')

    # 3) ir para a posição segura
    check(arm.set_position(**SAFE, speed=SPEED, wait=True), 'posição segura')
    print('Na posição segura.')

    # 4) quadrado no ar à volta da posição segura
    x0, y0 = SAFE['x'], SAFE['y']
    cantos = [(x0 + LADO, y0 + LADO), (x0 + LADO, y0 - LADO),
              (x0 - LADO, y0 - LADO), (x0 - LADO, y0 + LADO),
              (x0 + LADO, y0 + LADO)]
    for x, y in cantos:
        check(arm.set_position(x=x, y=y, z=SAFE['z'], roll=180, pitch=0, yaw=0,
                               speed=SPEED, wait=True), 'quadrado')
    print('Quadrado feito.')

    # 5) aceno: roda o pulso (junta 6) para um lado e para o outro
    for ang in (30, -60, 60, -30):
        check(arm.set_servo_angle(servo_id=6, angle=ang, relative=True,
                                  speed=ANG_SPEED, wait=True), 'aceno')
    print('Olá! 👋')

    # 6) voltar à posição segura
    check(arm.set_position(**SAFE, speed=SPEED, wait=True), 'regressar')
    print('Terminado, de volta à posição segura.')

finally:
    arm.disconnect()
