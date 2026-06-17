import pandas as pd
df=pd.read_csv("C:/Users/jbvid/Documents/Trabajos Universidad/Programación/Python/Trabajo películas/peliculas.csv")
mydataset={
    "titulo":df["titulo"],
    "genero":df["genero"],
    "calificacion":df["calificacion"]
}
df_restringido=pd.DataFrame(mydataset)
clasica=[]
for anio in df["anio"]:
    if anio<1995:
        clasica.append("Si")
    else:
        clasica.append("No")
df_restringido["clasica"]=clasica
apreciacion=[]
for calificacion in df["calificacion"]:
    if calificacion>=8.5:
        apreciacion.append("Excelente")
    if calificacion<8.5 and calificacion>=7:
        apreciacion.append("Buena")
    if calificacion<7 and calificacion>=5:
        apreciacion.append("Regular")
    if calificacion<5 and calificacion>=3:
        apreciacion.append("Mala")
    if calificacion<3 and calificacion>=0:
        apreciacion.append("Pesima")
df_restringido["apreciacion"]=apreciacion
print(df_restringido)
df_restringido.to_csv("C:/Users/jbvid/Documents/Trabajos Universidad/Programación/Python/Trabajo películas/resultado.csv")
promedio_genero=df.groupby("genero")["calificacion"].mean()
print(promedio_genero)
peliculas_genero=df.groupby("genero").size()
print(peliculas_genero)
mydataset_calculos={
    "promedio_calificacion_por_genero": promedio_genero,
    "peliculas_por_genero": peliculas_genero
}
df_calculos=pd.DataFrame(mydataset_calculos)
print(df_calculos)
df_calculos.to_csv("C:/Users/jbvid/Documents/Trabajos Universidad/Programación/Python/Trabajo películas/salida_calculos.csv",)