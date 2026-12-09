from basedatos import Base, motor

import responsable  # importarlos registra los modelos en Base.metadata
import tarea

# Script de desarrollo: deja las tablas como recién nacidas. Borra lo que haya.
Base.metadata.drop_all(motor)
Base.metadata.create_all(motor)

print("Tablas registradas:", sorted(Base.metadata.tables))
