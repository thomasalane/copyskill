"""Atalhos para rodar a skill de pesquisa (feita para Mac) no Windows, sem editar o repositório dela.

sysctl: responde a `sysctl -n hw.physicalcpu`, que o transcrever.py usa para escolher o número de
        threads do whisper. No Windows o comando não existe e a transcrição quebraria.
gcloud: repassa para o gcloud.cmd do Google Cloud SDK. O Python (subprocess sem shell) só acha .exe,
        então o subir_drive.py não encontraria o gcloud.
"""
import ctypes
import os
import shutil
import subprocess
import sys


def _nucleos_fisicos():
    try:
        k = ctypes.WinDLL("kernel32", use_last_error=True)
        n = ctypes.c_ulong(0)
        k.GetLogicalProcessorInformationEx(0, None, ctypes.byref(n))  # 0 = RelationProcessorCore
        buf = ctypes.create_string_buffer(n.value)
        if not n.value or not k.GetLogicalProcessorInformationEx(0, buf, ctypes.byref(n)):
            raise OSError("GetLogicalProcessorInformationEx falhou")
        total = pos = 0
        while pos < n.value:  # um registro por núcleo físico; o 2º DWORD é o tamanho do registro
            total += 1
            pos += int.from_bytes(buf.raw[pos + 4:pos + 8], "little")
        return total
    except Exception:
        return max(1, (os.cpu_count() or 2) // 2)


def sysctl():
    args = sys.argv[1:]
    valores = {"hw.physicalcpu": _nucleos_fisicos, "hw.logicalcpu": lambda: os.cpu_count() or 1,
               "hw.ncpu": lambda: os.cpu_count() or 1}
    so_valor = bool(args) and args[0] == "-n"
    chaves = args[1:] if so_valor else args
    if len(chaves) != 1 or chaves[0] not in valores:
        print("sysctl (atalho Windows): só suporta %s" % ", ".join(valores), file=sys.stderr)
        return 1
    v = valores[chaves[0]]()
    print(v if so_valor else "%s: %s" % (chaves[0], v))
    return 0


def gcloud():
    real = shutil.which("gcloud.cmd")
    if not real:
        print("gcloud não encontrado: instale o Google Cloud SDK", file=sys.stderr)
        return 1
    return subprocess.run([real, *sys.argv[1:]]).returncode
