# La base v6 que usan los ejercicios con base de datos del Sprint 5

Es el Sistema de Gestión v6 de la entrega final del Sprint 4, apuntando a su propia base
`inadaptados_sprint5`. Para dejarla lista (desde esta carpeta):

```
createdb -U postgres inadaptados_sprint5      # una sola vez
python -m alembic upgrade head
python sembrar.py
```
