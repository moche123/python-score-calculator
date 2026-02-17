# utils functions 

def math_average(califications):
    """Calcula el promedio aritmético simple."""
    return sum(califications) / len(califications) if califications else 0

def print_lists(subject_name_list=None, subject_calification_list=None):
    """Muestra en pantalla el estado actual de ambas listas."""
    subject_name_list = subject_name_list or []
    subject_calification_list = subject_calification_list or []
    
    print("\n" + "="*30)
    print("ESTADO ACTUAL DE DATOS")
    print("="*30)
    print(f"Materias: {subject_name_list}")
    print(f"Calificaciones: {subject_calification_list}")
    print("="*30)

def show_menu_options():
    """Muestra el menú principal."""
    print("\nCalculadora de promedios escolares")
    print("----------------------------------\n")
    print("Seleccione una opcion")
    print("1. Ingresar materias y calificaciones")
    print("2. Ver materias y calificaciones")
    print("3. Calcular promedio")
    print("4. Determinar estado (aprobados/reprobados)")
    print("5. Encontrar extremos (Máx/Mín)")
    print("6. Terminar programa\n")


# core functions

def enter_scores(subject_name_list=None, subject_calification_list=None):
    """
    permita al usuario introducir el nombre de una materia y su calificación correspondiente. Esta función debe:
    Solicitar al usuario que ingrese el nombre de la materia
    Solicitar la calificación (validando que sea un número entre 0 y 10)
    Almacenar ambos datos en dos listas separadas (una para nombres y otra para calificaciones)
    Preguntar si desea continuar ingresando más materias
    Retornar ambas listas cuando el usuario decida terminar 
    """
    if subject_name_list is None: subject_name_list = []
    if subject_calification_list is None: subject_calification_list = []

    print("\nNota: Si un dato queda incompleto, la materia no se registrará.")
    
    while True:
        subject_name = input("\nIngrese el nombre de la materia (Enter para salir): ").strip()
        if not subject_name:
            break

        if subject_name.lower() in [s.lower() for s in subject_name_list]:
            print(f"¡Atención! '{subject_name}' ya existe. Intente con un nombre distinto.")
            continue

        while True:
            try:
                input_calif = input(f"Ingrese calificación para {subject_name} (0-20) (Enter para cancelar materia): ").strip()
                if not input_calif:
                    print("Registro de materia cancelado.")
                    break
                
                calif = int(input_calif)
                if 0 <= calif <= 20:
                    subject_name_list.append(subject_name)
                    subject_calification_list.append(calif)
                    break
                else:
                    print("Error: El rango permitido es de 0 a 20.")
            except ValueError:
                print("Error: Por favor, ingrese un número entero válido.")

        continuar = input("¿Desea agregar otra materia? (1: Sí / Enter: No): ").strip()
        if continuar != "1":
            break
            
    return subject_name_list, subject_calification_list


def calculate_average(califications):
    """
    reciba una lista de calificaciones y devuelva el promedio de todas ellas.
    """
    if not califications:
        return "El promedio es 0 (No hay datos registrados)."
    
    promedio = math_average(califications)
    return f"El promedio general es: {promedio:.2f}"


def determine_status(califications, threshold=10.5):
    """
    reciba la lista de calificaciones y un valor umbral (por defecto 10.5), y devuelva dos listas: una con 
    los índices de las materias aprobadas y otra con los índices de las reprobadas.
    """
    approved_idx = []
    failed_idx = []
    for i, cal in enumerate(califications):
        if cal >= threshold:
            approved_idx.append(i)
            

    for i, cal in enumerate(califications):
        if cal < threshold:
            failed_idx.append(i)

    return approved_idx, failed_idx

def find_extremes(califications):
    """
    identifique el índice de la calificación más alta y el índice de la más baja en la lista de calificaciones.
    """
    if not califications:
        return None, None
    
    idx_max = califications.index(max(califications))
    idx_min = califications.index(min(califications))
    return idx_max, idx_min

#main

def main():
    subjects = []
    scores = []
    
    while True:
        show_menu_options()
        option = input("Ingrese una opción: ").strip()
        
        if option == "6" or option == "":
            if not subjects:
                print("\nSaliendo... No se registraron datos para el resumen.")
            else:
                print("\n" + "!"*40)
                print("        RESUMEN FINAL")
                print("!"*40)
                
                print_lists(subjects, scores)
                
                print(f"\n> {calculate_average(scores)}")
                
                ap_idx, rep_idx = determine_status(scores, 10.5)
                print(f"> Materias aprobadas: {[subjects[i] for i in ap_idx]}")
                print(f"> Materias reprobadas: {[subjects[i] for i in rep_idx]}")
                
                idx_max, idx_min = find_extremes(scores)
                if idx_max is not None:
                    print(f"> Mejor calificación: {subjects[idx_max]} con {scores[idx_max]}")
                    print(f"> Menor calificación: {subjects[idx_min]} con {scores[idx_min]}")
                
                print("\nSaliendo del programa...")
            break
            
        if option == "1": 
            subjects, scores = enter_scores(subjects, scores)
        
        elif option == "2": 
            if not subjects:
                print("\n[!] La lista está vacía actualmente.")
            else:
                print_lists(subjects, scores)
        
        elif option == "3": 
            print(f"\n>>> {calculate_average(scores)}")
        
        elif option == "4":
            if not scores:
                print("\n[!] Primero debe ingresar calificaciones.")
                continue
            try:
                u = input("Defina el umbral de aprobación (Default 10.5): ").strip()
                threshold = float(u) if u else 10.5
                ap_idx, rep_idx = determine_status(scores, threshold)
                
                print(f"\n--- Resultados (Umbral: {threshold}) ---")
                print(f"Aprobadas: {[subjects[i] for i in ap_idx]}")
                print(f"Reprobadas: {[subjects[i] for i in rep_idx]}")
            except ValueError:
                print("Error: El umbral debe ser un número.")

        elif option == "5":
            idx_max, idx_min = find_extremes(scores)
            if idx_max is not None:
                print(f"\n--- Extremos en notas ---")
                print(f"Puntaje más alto: {subjects[idx_max]} ({scores[idx_max]})")
                print(f"Puntaje más bajo: {subjects[idx_min]} ({scores[idx_min]})")
            else:
                print("\n[!] No hay datos para comparar.")
        
        else:
            print("\n[!] Opción no válida, intente de nuevo.")

if __name__ == "__main__":
    main()