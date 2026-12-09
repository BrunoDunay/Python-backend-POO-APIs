from basedatos import Base, motor
import modelos  # noqa: F401  importarlo es lo que registra los modelos en Base.metadata

# Script de desarrollo: deja la base como recién nacida. Borra lo que haya.
Base.metadata.drop_all(motor)
Base.metadata.create_all(motor)
print("Tablas registradas:", sorted(Base.metadata.tables))
