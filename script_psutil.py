import psutil

cpu_stats = psutil.cpu_stats()

print("\n")
print("Statistiques CPU :")
print("Pourcentage d'utilisation CPU : " + str(psutil.cpu_percent(interval=1)) + " %")
print("Nombre de context switches depuis le démarrage : " + str(cpu_stats.ctx_switches))
print("Nombre d'interruptions depuis le démarrage : " + str(cpu_stats.interrupts))
print("Nombre d'appels système depuis le démarrage : " + str(cpu_stats.syscalls))
print("\n")

list_disk = psutil.disk_partitions()

for disk in list_disk:
    disk_usage = psutil.disk_usage(disk[0])
    print("Le disque " + disk[0] + " est utilisé à : " + str(disk_usage.percent) + " %")
    print(
        "Il reste " + str(round(disk_usage.free*0.000000001,2)) + " Go d'espace libre sur un total de " + 
        str(round(disk_usage.total*0.000000001,2)) + " Go \n"
        )

    if disk_usage.percent > 90:
        print(f"Veuillez libérer de l'espace sur le disque {disk[0]} \n")

