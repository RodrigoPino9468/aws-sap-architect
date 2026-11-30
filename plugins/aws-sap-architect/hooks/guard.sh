#!/usr/bin/env bash
# Envoltorio del guardia de solo lectura (hook PreToolUse sobre herramientas MCP).
#
# 1. Prefiltro barato: si la entrada no menciona a los agentes del plugin, termina
#    sin opinar y no lanza Python. Así el hook casi no cuesta en las sesiones
#    normales del usuario.
# 2. Si la menciona, entrega la entrada a readonly_guard.py, que decide con
#    precisión. Prueba python3, python y py, en ese orden, y usa el primero que
#    responde con un código válido (0 o 2).
# 3. Si ningún intérprete funciona, bloquea la llamada (código 2): el guardia
#    falla cerrado.

input=$(cat)

case "$input" in
  *aws-sap-architect*|*aws-sap-reviewer*) ;;
  *) exit 0 ;;
esac

guard_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)

for py in python3 python py; do
  command -v "$py" >/dev/null 2>&1 || continue
  output=$(printf '%s' "$input" | "$py" "$guard_dir/readonly_guard.py" 2>/dev/null)
  status=$?
  if [ "$status" -eq 0 ] || [ "$status" -eq 2 ]; then
    printf '%s' "$output"
    exit "$status"
  fi
done

echo "aws-sap-architect: no se encontró Python 3 para el guardia de solo lectura; la llamada se bloquea." >&2
exit 2
