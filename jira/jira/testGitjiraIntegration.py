from enum import Enum
class ProgramState(Enum):
    INICIAR_SESION = 0
    SESION_INICIADA = 0 
    BLOQUEADA = 0

state = ProgramState.INICIAR_SESION

def start():
    print("Start")

def update():
    cerrar_programa = False
